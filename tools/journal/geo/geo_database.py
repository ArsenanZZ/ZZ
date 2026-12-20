"""Prepare the bundled DB-IP City Lite file once per warm FC instance."""

import gzip
import os
import shutil
import tempfile
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def database_path():
    archive = Path(__file__).with_name("dbip-city-lite.mmdb.gz")
    # A fresh path prevents a reused sandbox from selecting an older release.
    with tempfile.NamedTemporaryFile(prefix="journal-geo-", suffix=".mmdb", delete=False) as local:
        try:
            with gzip.open(archive, "rb") as compressed:
                shutil.copyfileobj(compressed, local, length=1024 * 1024)
        except Exception:
            os.unlink(local.name)
            raise
        return local.name
