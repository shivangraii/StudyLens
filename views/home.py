"""Landing page: hero, marquee, features, live-looking demo, pipeline, call to action, footer."""
from __future__ import annotations

import streamlit as st

from ui import graphics as G
from ui.components import footer, head, md, socials


def cta(path: str, label: str, key: str) -> None:
    try:
        with st.container(key=key):
            st.page_link(path, label=label, icon=":material/arrow_forward:" if "secondary" not in key else None)
    except Exception:  # running outside st.navigation (tests / previews)
        st.markdown(f"**{label}**")


md('<div class="sl-home-marker"></div>')

# ------------------------------------------------------------------ hero
with st.container(key="hero"):
    md(G.motes_html(18, 3))
    left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")
    with left:
        md(
            """<div class="sl-hero-copy">
            <div class="sl-eyebrow">A multimodal study notebook</div>
            <h1 class="sl-h1">Every answer, <em>with its source</em> on the shelf.</h1>
            <p class="sl-lede">StudyLens reads your lectures, PDFs, slides and web pages together, then answers with the page numbers and video timestamps that prove it.</p>
            </div>"""
        )
        c1, c2, _ = st.columns([1.25, 1, 0.35])
        with c1:
            cta("views/reading_room.py", "Enter the Reading Room", "cta_primary")
        with c2:
            cta("views/how_it_works.py", "How it works", "cta_secondary")
        md('<div class="sl-trust"><span>Hybrid search</span><span>Re-ranked</span><span>Citation-checked</span><span>Hindi · English</span></div>')
    with right:
        md(G.bookshelf_svg())
    md(f'<div class="sl-edge-wrap">{G.book_edge_svg("#f6efe0")}</div>')

# ------------------------------------------------------------------ marquee
items = [
    ("file", "PDF papers"), ("slides", "Lecture slides"), ("play", "YouTube lectures"), ("mic", "Podcasts & audio"),
    ("globe", "Web articles"), ("text", "Your own notes"), ("lang", "Hindi · Hinglish · English"),
]
row = "".join(f"<span>{G.icon(i, 22)}{t}<b>◆</b></span>" for i, t in items)
md(f'<div class="sl-marquee" aria-label="Supported sources"><div class="sl-marquee-track">{row}{row}</div></div>')

# ------------------------------------------------------------------ features
cards = [
    ("quote", "Citations you can click", "Every claim ends in a numbered chip. Open it to see the exact passage, the page number, or the YouTube moment it came from."),
    ("venn", "Hybrid retrieval", "Meaning-based vector search and exact-word BM25 run side by side, then Reciprocal Rank Fusion merges the two shortlists."),
    ("rank", "A second opinion", "A cross-encoder re-reads the top candidates against your question and keeps only the six strongest passages."),
    ("shield", "Fact-checked answers", "An optional verifier re-reads each sentence against the passage it cites and flags anything the sources do not support."),
    ("cards", "Study Studio", "Turn a shelf into a summary, an interactive quiz or flip-cards, all generated from your own material."),
    ("lang", "Speaks your language", "Ask in English, Hindi or Hinglish. Transcripts come from captions first and Whisper when captions are missing."),
]
tiles = "".join(
    f'<div class="sl-card sl-reveal"><div class="no">No. {i + 1:02d}</div><div class="ico">{G.icon(ic, 30, "")}</div><h3>{t}</h3><p>{d}</p></div>'
    for i, (ic, t, d) in enumerate(cards)
)
md(f'<section class="sl-sec">{head("What the librarian does", "Everything a good librarian would do for you", "Six habits that make an answer something you can trust, not just something that sounds right.", center=True)}<div class="sl-features">{tiles}</div></section>')

# ------------------------------------------------------------------ live demo (CSS-animated)
md(
    f"""<section class="sl-sec alt"><div class="sl-demo">
    <div class="sl-reveal">{head("See it work", "Ask the way you would ask a librarian", "No keyword guessing. Ask a natural question and follow up. StudyLens rewrites follow-ups into stand-alone searches before it looks.")}
    <ul><li>{G.icon("play", 22)}<span>Video answers jump to the exact second the lecturer says it.</span></li>
    <li>{G.icon("file", 22)}<span>Document answers name the page, so verifying takes five seconds.</span></li>
    <li>{G.icon("stamp", 22)}<span>If your sources do not say it, StudyLens says so instead of guessing.</span></li></ul></div>
    <div class="sl-chat sl-reveal" aria-label="Animated example conversation"><div class="bar"><i></i><i></i><i></i></div>
    <div class="sl-q"><span>Where is gradient descent explained, and why?</span></div>
    <div class="sl-a">It is introduced as repeatedly stepping parameters against the loss gradient<sup class="sl-cite">1</sup>, and the notes explain why the learning rate must stay small<sup class="sl-cite">2</sup>.</div>
    <div class="sl-cards-mini">
      <div class="sl-catalog"><div class="top"><span>Video · 12:34</span><span>No. 1</span></div><div class="title">lecture-04.mp4</div><div class="body">…we step opposite the gradient…</div></div>
      <div class="sl-catalog"><div class="top"><span>PDF · p.7</span><span>No. 2</span></div><div class="title">ml-notes.pdf</div><div class="body">A large step size can diverge…</div></div>
    </div></div></div></section>"""
)

# ------------------------------------------------------------------ pipeline
md(
    f"""<section class="sl-sec sl-pipe-sec">{head("Under the hood", "From the shelf to the citation", "Five stations, the same path for every question. Nothing is skipped and nothing is invented.", center=True)}{G.pipeline_svg("hp")}</section>"""
)

# ------------------------------------------------------------------ call to action
with st.container(key="cta"):
    a, b = st.columns([1.1, 1], gap="large", vertical_alignment="center")
    with a:
        md(head("Your sources are waiting", "Ready to borrow some knowledge?", "Open the Reading Room, pick a shelf and ask your first question. Or follow the build on GitHub and LinkedIn."))
        cta("views/reading_room.py", "Open the Reading Room", "cta_final")
        md(socials())
    with b:
        md(
            f"""<div class="sl-libcard"><div class="hd"><b>StudyLens</b><small>LIBRARY CARD</small></div>
            <div class="row"><span>Borrower</span><span>You, the curious</span></div><div class="row"><span>Shelf</span><span>Your own sources</span></div>
            <div class="row"><span>Loan period</span><span>As long as you like</span></div><div class="row"><span>Due back</span><span>Never. Keep asking</span></div>
            <div class="stamp">ALWAYS CITED</div><div class="bc">{G.barcode_svg(7)}</div></div>"""
        )

md(footer())
