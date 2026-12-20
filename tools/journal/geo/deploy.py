"""Deploy only the dedicated Hong Kong journal function using temporary STS credentials."""

import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

import oss2
from alibabacloud_fc20230330 import models
from alibabacloud_fc20230330.client import Client
from alibabacloud_tea_openapi.models import Config

ACCOUNT = "1345991126593546"
REGION = "cn-hongkong"
FUNCTION = "zz-journal-geo"
BUCKET = "zz-journal-geo-" + ACCOUNT
ROLE = f"acs:ram::{ACCOUNT}:role/zz-journal-geo-runtime"
TRIGGER = "journal-http"
CODE = "deploy/journal-geo.zip"
OWNER = "ArsenanZZ/ZZ journal geography"


def without_missing(call, resource):
    try:
        return call()
    except Exception as exc:
        if getattr(exc, "code", None) in {resource + "NotFound", resource + "NotExist"}:
            return None
        raise


def assert_log_free(function):
    logs = function.log_config
    if logs and (logs.project or logs.logstore or logs.enable_request_metrics or logs.enable_instance_metrics):
        raise ValueError("The function has logging or log-backed metrics configured. Disable them before publishing.")
    if function.tracing_config and function.tracing_config.type not in (None, ""):
        raise ValueError("Disable tracing before publishing.")


def deploy(artifact):
    ak = os.environ["ALIBABA_CLOUD_ACCESS_KEY_ID"]
    sk = os.environ["ALIBABA_CLOUD_ACCESS_KEY_SECRET"]
    token = os.environ["ALIBABA_CLOUD_SECURITY_TOKEN"]
    fc = Client(Config(access_key_id=ak, access_key_secret=sk, security_token=token, type="sts",
                       endpoint="fcv3.cn-hongkong.aliyuncs.com", region_id=REGION))
    auth = oss2.StsAuth(ak, sk, token, auth_version=oss2.AUTH_VERSION_4)
    bucket = oss2.Bucket(auth, "https://oss-cn-hongkong.aliyuncs.com", BUCKET, region=REGION)

    def current():
        return fc.get_function(FUNCTION, models.GetFunctionRequest()).body

    existing = without_missing(current, "Function")
    if existing:
        if existing.description != OWNER or existing.role != ROLE:
            raise ValueError("Name is already in use by a different function.")
        assert_log_free(existing)

    try:
        acl = bucket.get_bucket_acl().acl
    except oss2.exceptions.NoSuchBucket:
        bucket.create_bucket(oss2.BUCKET_ACL_PRIVATE)
        bucket.put_bucket_public_access_block(True)
        acl = bucket.get_bucket_acl().acl
    if (acl != oss2.BUCKET_ACL_PRIVATE or bucket.get_bucket_logging().target_bucket or
            not bucket.get_bucket_public_access_block().block_public_access):
        raise ValueError("The dedicated aggregate bucket must block public access, use private ACLs and have access logging disabled.")

    bucket.put_object_from_file(CODE, str(artifact))
    settings = dict(
        description=OWNER, code=models.InputCodeLocation(oss_bucket_name=BUCKET, oss_object_name=CODE),
        role=ROLE, handler="index.handler", runtime="python3.10", cpu=0.5, memory_size=512,
        disk_size=512, timeout=30, instance_concurrency=1, internet_access=False,
        log_config=models.LogConfig(enable_instance_metrics=False, enable_request_metrics=False),
        environment_variables={"GEO_BUCKET": BUCKET},
    )
    if existing:
        fc.update_function(FUNCTION, models.UpdateFunctionRequest(body=models.UpdateFunctionInput(**settings)))
    else:
        fc.create_function(models.CreateFunctionRequest(body=models.CreateFunctionInput(function_name=FUNCTION, **settings)))

    for _ in range(24):
        function = current()
        assert_log_free(function)
        if function.state == "Failed" or function.last_update_status == "Failed":
            raise ValueError("The function could not become active.")
        if function.state in (None, "Active") and function.last_update_status in (None, "Successful"):
            break
        time.sleep(3)
    else:
        raise ValueError("Timed out waiting for an active function.")

    def get_trigger():
        return fc.get_trigger(FUNCTION, TRIGGER).body

    trigger = without_missing(get_trigger, "Trigger")
    trigger_config = json.dumps({"authType": "anonymous", "methods": ["GET", "POST", "OPTIONS"]})
    if trigger is None:
        obj = models.CreateTriggerInput(trigger_name=TRIGGER, trigger_type="http", qualifier="LATEST",
                                        description=OWNER, trigger_config=trigger_config)
        fc.create_trigger(FUNCTION, models.CreateTriggerRequest(body=obj))
    else:
        if trigger.trigger_type != "http" or trigger.description != OWNER:
            raise ValueError("Name is already in use by a different trigger.")
        # Respect a deliberate decision to disable the default public test hostname.
        prior = json.loads(trigger.trigger_config)
        if prior.get("authType") != "anonymous" or set(prior.get("methods", [])) != {"GET", "POST", "OPTIONS"}:
            raise ValueError("Unexpected trigger access configuration. Inspect it before updating.")
    trigger = get_trigger()
    target = trigger.http_trigger.url_internet
    if json.loads(trigger.trigger_config).get("disableURLInternet"):
        target = "https://stats.zhennanzhang.com"
    host = urlsplit(target)
    if (host.scheme != "https" or host.path not in ("", "/") or host.query or host.fragment or
            not (host.netloc == "stats.zhennanzhang.com" or
                 re.fullmatch(r"[a-z0-9-]+\.cn-hongkong\.fcapp\.run", host.netloc))):
        raise ValueError("Unexpected trigger URL from FC.")
    # Real HTTP check, including database open and private storage access. No article is counted.
    for attempt in range(4):
        try:
            with urllib.request.urlopen(target.rstrip("/") + "/health", timeout=40) as response:
                if response.getcode() == 200 and json.load(response) == {"ok": True}:
                    print("Hong Kong FC and private aggregate storage are healthy.")
                    return
        except OSError:
            if attempt == 3:
                raise
        time.sleep(3)
    raise ValueError("The deployed function failed its read-only health check.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("zip", type=Path)
    try:
        deploy(parser.parse_args().zip)
    except Exception as exc:
        # Avoid dumping credential-bearing SDK request objects into the workflow log.
        code = getattr(exc, "code", None) or type(exc).__name__
        message = str(exc) if isinstance(exc, ValueError) else "Check the named RAM role and cloud resource configuration."
        print(f"Journal geo deployment stopped ({code}). {message}", file=sys.stderr)
        sys.exit(1)
