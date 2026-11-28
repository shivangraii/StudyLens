"""Session + engine plumbing shared by every page."""
from __future__ import annotations

import os

import streamlit as st

from studylens.config import Config


def bridge_secrets() -> None:
    """Expose Streamlit-Cloud secrets as environment variables so studylens.config sees them (local .env still works)."""
    try:
        for key, value in st.secrets.items():
            if isinstance(value, (str, int, float, bool)) and key not in os.environ:
                os.environ[key] = str(value)
    except Exception:
        pass  # no secrets file locally: that's fine


@st.cache_resource(show_spinner="Opening the library…")
def get_engine():
    from studylens.engine import StudyLens

    bridge_secrets()
    engine = StudyLens(Config())
    engine.warmup()
    return engine


def cfg() -> Config:
    bridge_secrets()
    return Config()
