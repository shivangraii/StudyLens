"""Smoke-test every page with Streamlit's AppTest, using a stubbed engine (no network, no models)."""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("EMBED_MODEL", "hashing")
os.environ.setdefault("ENABLE_RERANKER", "0")
sys.path.insert(0, str(ROOT))

st_testing = pytest.importorskip("streamlit.testing.v1")


@pytest.mark.parametrize("page", ["views/home.py", "views/how_it_works.py", "views/about.py"])
def test_static_pages_render(page):
    at = st_testing.AppTest.from_file(str(ROOT / page), default_timeout=30).run()
    assert not at.exception, [e.value for e in at.exception]
