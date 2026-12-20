import base64
import json
import sys
import unittest
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch

import index


def event(method="POST", path="/read", body="chicago-marathon", **kwargs):
    return json.dumps({
        "rawPath": path, "body": body,
        "headers": {"origin": index.ORIGIN, "content-type": "text/plain; charset=UTF-8"},
        "requestContext": {"http": {"method": method, "sourceIp": "192.0.2.1"}},
        **kwargs,
    })


class HandlerTests(unittest.TestCase):
    def test_known_visible_read_saves_only_place(self):
        location = ("US", "Kentucky", "Louisville")
        with patch.object(index, "published_slugs", return_value={"chicago-marathon"}), \
             patch.object(index, "bucket_for", return_value="private-bucket"), \
             patch.object(index, "locate", return_value=location) as locate, \
             patch.object(index, "increment") as increment:
            headers = {"origin": index.ORIGIN, "content-type": "text/plain", "X-Forwarded-For": "198.51.100.1"}
            encoded = base64.b64encode(b"chicago-marathon").decode()
            result = index.handler(event(headers=headers, body=encoded, isBase64Encoded=True), None)
            self.assertEqual(result["statusCode"], 204)
            locate.assert_called_once_with("192.0.2.1")
            increment.assert_called_once_with("private-bucket", location)
            self.assertEqual(result["body"], "")

    def test_post_rejects_invalid_input_without_storage(self):
        with patch.object(index, "published_slugs", return_value={"chicago-marathon"}), \
             patch.object(index, "bucket_for") as bucket:
            for payload, code in [
                (event(headers={}), 403),
                (event(headers={"origin": "null"}), 403),
                (event(headers={"origin": index.ORIGIN, "content-type": "application/json"}), 415),
                (event(body="arbitrary-slug"), 400),
                (event(body="long" * 1000), 400),
                (event(body="!!!", isBase64Encoded=True), 400),
                (event(method="GET"), 405),
                (event(path="/report", method="GET"), 404),
                (event(body='{"action":"owner-report"}'), 400),
            ]:
                self.assertEqual(index.handler(payload, None)["statusCode"], code)
            bucket.assert_not_called()

    def test_location_record_fields_and_missing_coverage(self):
        reader = Mock()
        record = {"country": {"iso_code": "CN"},
                  "city": {"names": {"en": "Foshan"}},
                  "subdivisions": [{"names": {"en": "Guangdong"}}],
                  "location": {"latitude": 0.1, "longitude": 0.2}}
        reader.get.side_effect = [record, None, ValueError("bad lookup")]
        with patch.object(index, "database", return_value=reader):
            self.assertEqual(index.locate("::ffff:8.8.8.8"), ("CN", "Guangdong", "Foshan"))
            reader.get.assert_called_once_with("8.8.8.8")
            self.assertEqual(index.locate("2606:4700:4700::1111"), index.UNKNOWN)
            self.assertEqual(index.locate("9.9.9.9"), index.UNKNOWN)
            for bad in ["", "10.0.0.1", "::1", "ff02::1", None]:
                self.assertEqual(index.locate(bad), index.UNKNOWN)
            self.assertEqual(reader.get.call_count, 3)

    def test_private_hk_bucket_uses_current_role_and_v4(self):
        sdk = Mock()
        sdk.AUTH_VERSION_4 = "v4"
        context = SimpleNamespace(credentials=SimpleNamespace(
            access_key_id="id", access_key_secret="secret", security_token="token"))
        with patch.dict(sys.modules, {"oss2": sdk}), patch.dict("os.environ", {"GEO_BUCKET": "private"}):
            result = index.bucket_for(context)
        sdk.StsAuth.assert_called_once_with("id", "secret", "token", auth_version="v4")
        sdk.Bucket.assert_called_once_with(sdk.StsAuth.return_value, index.ENDPOINT, "private",
                                           connect_timeout=3, region="cn-hongkong")
        self.assertIs(result, sdk.Bucket.return_value)

    def test_oss_explicit_conflict_retries_uncertain_commit_does_not(self):
        errors = ModuleType("oss2.exceptions")
        errors.NotFound = type("NotFound", (Exception,), {})
        errors.NoSuchKey = type("NoSuchKey", (Exception,), {})
        errors.PositionNotEqualToLength = type("PositionNotEqualToLength", (Exception,), {})
        bucket = Mock()
        place = ("CA", "Ontario", "Toronto")
        manifest = index.counter_key(place)
        with patch.dict(sys.modules, {"oss2.exceptions": errors}), patch("index.time.sleep"):
            bucket.get_object_meta.side_effect = [errors.NoSuchKey(), SimpleNamespace(content_length=1)]
            bucket.append_object.side_effect = [errors.PositionNotEqualToLength(), None]
            index.increment(bucket, place)
            self.assertEqual([call.args for call in bucket.append_object.call_args_list],
                             [(manifest, 0, b"1"), (manifest, 1, b"1")])
            bucket.reset_mock(side_effect=True)
            bucket.get_object_meta.return_value = SimpleNamespace(content_length=5)
            bucket.append_object.side_effect = TimeoutError()
            with self.assertRaises(TimeoutError):
                index.increment(bucket, place)
            self.assertEqual(bucket.append_object.call_count, 1)

    def test_private_report_across_pages_without_visitor_fields(self):
        page = lambda rows, token: SimpleNamespace(
            object_list=[SimpleNamespace(key=index.counter_key(place), size=n) for place, n in rows],
            is_truncated=bool(token), next_continuation_token=token)
        bucket = Mock()
        bucket.list_objects_v2.side_effect = [
            page([(("US", "Kentucky", "Louisville"), 13)], "more"),
            page([(index.UNKNOWN, 3), (("CN", "", ""), 2), (("US", "Kentucky", "Lexington"), 4)], "")]
        with patch.object(index, "bucket_for", return_value=bucket):
            result = index.handler('{"action":"owner-report"}', None)
        self.assertEqual(result["total"], 22)
        self.assertEqual(result["countries"][0], {"code":"US","views":17})
        self.assertEqual(result["regions"][0], {"code":"US","region":"Kentucky","views":17})
        self.assertEqual(len(result["places"]), 4)
        self.assertEqual(result["places"][0], {"code": "US", "region": "Kentucky", "city": "Louisville", "views": 13})
        self.assertEqual(bucket.list_objects_v2.call_args.kwargs["continuation_token"], "more")

    def test_storage_failure_returns_no_request_data(self):
        with patch.object(index, "published_slugs", return_value={"chicago-marathon"}), \
             patch.object(index, "bucket_for", side_effect=RuntimeError("sensitive error detail")):
            result = index.handler(event(), None)
            self.assertEqual(result["statusCode"], 503)
            self.assertEqual(result["body"], "")


if __name__ == "__main__":
    unittest.main()
