"""About StudyLens and its builder."""
from __future__ import annotations

import streamlit as st

from ui import components as C
from ui import graphics as G
from ui.components import md

md(C.banner("About", "Why StudyLens exists", "Study assistants answer with confidence and cite nothing. StudyLens was built on a simpler promise: if it cannot show where it read it, it should not say it."))

md(
    f"""<div class="sl-two sl-about-hero"><div>
    {C.head("The idea", "A study notebook that shows its work", "Notes live in PDFs, slides, lecture videos and browser tabs, and they never answer together. StudyLens puts them on one shelf, finds the passages that matter with hybrid search, and writes the answer with a clickable source for every claim. When the evidence is missing, it says so.")}
    <ul class="sl-steps"><li>Shelve anything: PDFs, slides, audio, YouTube, articles, pasted notes.</li>
    <li>Ask in English, Hindi or Hinglish and follow up naturally.</li>
    <li>Open any citation to read the passage or jump to the video moment.</li></ul></div>
    <div class="sl-libcard"><div class="hd"><b>StudyLens</b><small>BUILDER CARD</small></div>
    <div class="row"><span>Builder</span><span>Shivang Rai</span></div><div class="row"><span>Shelf</span><span>ML · retrieval · data</span></div>
    <div class="row"><span>Issued</span><span>2026</span></div><div class="row"><span>Status</span><span>Still building</span></div>
    <div class="stamp">OPEN SOURCE</div><div class="bc">{G.barcode_svg(21)}</div></div></div>"""
)

md('<div class="sl-rule"></div>')
c1, c2 = st.columns([1.2, 1], gap="large")
with c1:
    md(C.head("Find me", "Follow the build", "The code, the experiments and the write-ups live on GitHub; say hello on LinkedIn."))
    md(C.socials())
with c2:
    md(C.head("On the shelf next", "Roadmap"))
    md("<ul class='sl-sub' style='padding-left:1.2rem;line-height:1.9'><li>Slide-image search with SigLIP embeddings</li><li>Streaming answers</li><li>Multilingual embeddings (bge-m3) for Hindi sources</li><li>A two-voice audio overview of a shelf</li></ul>")

md('<div class="sl-rule"></div>')
md(C.head("Built with", "The stack, briefly"))
md('<div class="sl-badges"><span>Python</span><span>Streamlit</span><span>Qdrant</span><span>fastembed</span><span>BGE</span><span>BM25</span><span>RRF</span><span>Cross-encoder</span><span>faster-whisper</span><span>PyMuPDF</span><span>Groq-compatible LLMs</span></div>')

md(C.footer())
