"""Reusable HTML building blocks (all return strings; `md()` renders them)."""
from __future__ import annotations

import re
from datetime import datetime

import streamlit as st

from . import graphics as G
from .graphics import esc, flat

CITE_RE = re.compile(r"\[(\d+(?:\s*[,;]\s*\d+)*)\]")
TYPE_STYLE = {  # source type -> (spine colour, short tag)
    "pdf": ("#7b2d2f", "PDF"),
    "pptx": ("#b8812f", "PPT"),
    "video": ("#243447", "VID"),
    "audio": ("#5b3552", "AUD"),
    "web": ("#2d6a6a", "WEB"),
    "text": ("#46515e", "TXT"),
}
TYPE_LABEL = {"pdf": "PDF", "pptx": "Slides", "video": "Video", "audio": "Audio", "web": "Web page", "text": "Notes"}


def md(html: str) -> None:
    st.markdown(flat(html), unsafe_allow_html=True)


# ----------------------------------------------------------------------------- text helpers
def with_chips(text: str, valid: set[int] | None = None) -> str:
    """Escape model output, then turn [n] / [n, m] citation markers into styled chips."""
    safe = esc(text).replace("&quot;", '"').replace("&#x27;", "'").replace("$", r"\$")

    def repl(m: re.Match) -> str:
        nums = [int(x) for x in re.split(r"[,;]\s*", m.group(1))]
        if valid is not None and not any(n in valid for n in nums):
            return m.group(0)
        return "".join(f'<sup class="sl-cite">{n}</sup>' for n in nums if valid is None or n in valid)

    return CITE_RE.sub(repl, safe)


def section_title(icon_name: str, text: str) -> str:
    return f'<div class="sl-section-t">{G.icon(icon_name, 26)}<span>{esc(text)}</span></div>'


def head(eyebrow: str, title: str, sub: str = "", center: bool = False) -> str:
    cls = "sl-center" if center else ""
    sub_html = f'<p class="sl-sub">{sub}</p>' if sub else ""
    return f'<div class="{cls}"><div class="sl-eyebrow">{esc(eyebrow)}</div><h2 class="sl-h2">{title}</h2>{sub_html}</div>'


def banner(eyebrow: str, title: str, sub: str) -> str:
    return flat(
        f"""<div class="sl-banner"><svg class="bg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".7">{G._ICONS['book']}</svg>
        <div class="sl-eyebrow">{esc(eyebrow)}</div><h1>{esc(title)}</h1><p>{sub}</p></div>"""
    )


def empty_state(icon_name: str, title: str, text: str) -> str:
    return f'<div class="sl-empty">{G.icon(icon_name, 40)}<h4>{esc(title)}</h4><p>{text}</p></div>'


def loader(message: str) -> str:
    pages = "".join(f'<i class="pg" style="--k:{k}"></i>' for k in range(4))
    return f'<div class="sl-loader"><div class="sl-book3d"><i class="cover"></i>{pages}</div><span>{esc(message)}</span></div>'


# ----------------------------------------------------------------------------- shelf + cards
def spines(sources: list[dict]) -> str:
    if not sources:
        return flat(
            f"""<div class="sl-spines-wrap"><div class="sl-spines" style="justify-content:center;align-items:center">
            <span style="color:#d9b877;font:.9rem var(--type);letter-spacing:.14em;text-transform:uppercase">— empty shelf —</span></div><div class="sl-plank"></div></div>"""
        )
    items = []
    for i, s in enumerate(sources):
        color, tag = TYPE_STYLE.get(s["type"], TYPE_STYLE["text"])
        h = 120 + min(s["chunks"], 60) * 1.0
        items.append(
            f'<div class="sl-spine" style="--c:{color};--h:{h:.0f}px;--i:{i}" title="{esc(s["name"])} · {s["chunks"]} passages">'
            f'<span class="t">{tag}</span><b>{esc(s["name"])}</b></div>'
        )
    total = sum(s["chunks"] for s in sources)
    return flat(
        f"""<div class="sl-spines-wrap"><div class="sl-spines">{"".join(items)}</div><div class="sl-plank"></div>
        <div class="sl-shelf-meta"><span>{len(sources)} volume{"s" if len(sources) != 1 else ""}</span><span>{total} passages indexed</span></div></div>"""
    )


def catalog_card(chunk, n: int | None = None, max_chars: int = 420) -> str:
    snippet = " ".join(chunk.text.split())
    snippet = snippet[:max_chars] + ("…" if len(snippet) > max_chars else "")
    loc = chunk.location_label()
    call = f"{TYPE_LABEL.get(chunk.source_type, 'Source')}" + (f" · {loc}" if loc else "")
    mark = f"No. {n}" if n else ""
    return flat(
        f"""<div class="sl-catalog"><div class="top"><span>{esc(call)}</span><span>{mark}</span></div>
        <div class="title">{esc(chunk.source_name)}</div><div class="body">{esc(snippet)}</div></div>"""
    )


def seal(score: float | None) -> str:
    if score is None:
        return ""
    pct = round(score * 100)
    if score >= 0.999:
        return f'<span class="sl-seal"><i>✓</i>Citation check · all {pct}% supported</span>'
    cls = "" if score >= 0.7 else " warn"
    return f'<span class="sl-seal{cls}"><i>{"✓" if not cls else "!"}</i>Citation check · {pct}% supported</span>'


def flip_cards(cards: list[dict]) -> str:
    items = "".join(
        f'<div class="sl-flip" style="--i:{i}" tabindex="0"><div class="sl-flip-in"><div class="f">{esc(c["front"])}</div><div class="b">{esc(c["back"])}</div></div></div>'
        for i, c in enumerate(cards)
    )
    return f'<div class="sl-flipgrid">{items}</div>'


def score_quiz(items: list[dict], picked: list[str | None]) -> tuple[int, list[bool]]:
    ok = []
    for q, p in zip(items, picked):
        right = q["options"][int(q["answer_index"])]
        ok.append(p is not None and p == right)
    return sum(ok), ok


# ----------------------------------------------------------------------------- site chrome
def splash() -> str:
    letters = "".join(f'<span class="{"b" if i >= 5 else ""}" style="--i:{i}">{c}</span>' for i, c in enumerate("StudyLens"))
    return flat(
        f"""<div class="sl-splash" aria-hidden="true">{G.motes_html(22, 8)}
        <div class="sl-splash-stage">{G.logo_mark("sp", animate=True)}
        <div class="sl-splash-word">{letters}</div><div class="sl-splash-tag">Every answer, cited.</div><div class="sl-splash-bar"><i></i></div></div></div>"""
    )


def socials(ghost: bool = False) -> str:
    extra = " ghost" if ghost else ""
    gh_cls = "ghost" if ghost else "gh"
    li_cls = "ghost" if ghost else "li"
    return flat(
        f"""<div class="sl-social">
        <a class="{gh_cls}" href="{G.GITHUB_URL}" target="_blank" rel="noopener noreferrer">{G.social_icon("github")}<span>GitHub</span></a>
        <a class="{li_cls}" href="{G.LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">{G.social_icon("linkedin")}<span>LinkedIn</span></a></div>"""
    )


def footer() -> str:
    return flat(
        f"""<div class="sl-footer"><div class="grid"><div>
        <div class="brand">{G.logo_mark("ft")}<span>Study<em>Lens</em></span></div>
        <p>A multimodal study notebook that answers from your own shelf of PDFs, slides, lectures and web pages — and shows its sources every time.</p></div>
        {socials(ghost=True)}</div>
        <div class="small"><span>© {datetime.now().year} Shivang Rai · Built with Streamlit, Qdrant &amp; Python</span><span>Every answer, cited.</span></div></div>"""
    )
