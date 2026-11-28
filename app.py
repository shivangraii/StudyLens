"""StudyLens - Streamlit entrypoint: page config, library theme, animated intro, top navigation."""
from __future__ import annotations

from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent

st.set_page_config(
    page_title="StudyLens · every answer, cited",
    page_icon=str(ROOT / "assets" / "favicon.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)

from ui.components import md, splash  # noqa: E402  (after set_page_config)
from ui.state import bridge_secrets  # noqa: E402
from ui.theme import inject_theme  # noqa: E402

bridge_secrets()
inject_theme()
st.logo(str(ROOT / "assets" / "logo.svg"), icon_image=str(ROOT / "assets" / "logo_mark.svg"), size="large")

if not st.session_state.get("_intro_seen"):  # animated logo intro, once per visit
    md(splash())
    st.session_state["_intro_seen"] = True

pages = [
    st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
    st.Page("views/reading_room.py", title="Reading Room", icon=":material/menu_book:", url_path="reading-room"),
    st.Page("views/how_it_works.py", title="How it works", icon=":material/account_tree:", url_path="how-it-works"),
    st.Page("views/about.py", title="About", icon=":material/person:", url_path="about"),
]
try:
    nav = st.navigation(pages, position="top")
except TypeError:  # very old Streamlit: sidebar navigation
    nav = st.navigation(pages)
nav.run()
