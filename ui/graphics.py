"""All SVG / illustration art as small pure functions that return HTML strings.

Rules that keep Streamlit's markdown renderer happy:
  * no blank lines and no leading indentation inside HTML (else it is parsed as a code block) -> flat()
  * every inline <svg> gets a unique `uid` so gradient ids never collide
  * animation is CSS-only (SMIL / <script> are not reliable inside st.markdown)
"""
from __future__ import annotations

import html as _html
import random

GITHUB_URL = "https://github.com/shivangraii"
LINKEDIN_URL = "https://www.linkedin.com/in/shivangraii"

BOOK_COLORS = ["#7b2d2f", "#1f4b3f", "#243447", "#b8812f", "#5b3552", "#2d6a6a", "#a67c52", "#46515e", "#5d1f2b", "#4f6b3a"]


def flat(s: str) -> str:
    """Strip indentation + blank lines so markdown never mistakes HTML for a code block."""
    return "\n".join(line.strip() for line in s.strip().splitlines() if line.strip())


def esc(s: object) -> str:
    return _html.escape(str(s), quote=True)


# --------------------------------------------------------------------------- logo
def logo_mark(uid: str = "lm", animate: bool = False, size: str | None = None) -> str:
    """The StudyLens mark: an open book seen through a brass magnifying lens, with a bookmark ribbon."""
    d = (lambda t: f' style="--d:{t}s"') if animate else (lambda t: "")
    draw = "sl-draw" if animate else ""
    pop = "sl-pop" if animate else ""
    style = f' style="width:{size};height:{size}"' if size else ""
    return flat(f"""
    <svg class="sl-logo" viewBox="0 0 128 128" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="StudyLens logo"{style}>
    <defs>
      <linearGradient id="{uid}-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ecd29a"/><stop offset=".55" stop-color="#b8904f"/><stop offset="1" stop-color="#8d6a31"/></linearGradient>
      <linearGradient id="{uid}-cover" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6b58"/><stop offset="1" stop-color="#173a31"/></linearGradient>
      <radialGradient id="{uid}-glass" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#ffffff" stop-opacity=".75"/><stop offset=".6" stop-color="#f6efe0" stop-opacity=".25"/><stop offset="1" stop-color="#f6efe0" stop-opacity=".12"/></radialGradient>
    </defs>
    <path class="{pop}"{d(0.1)} d="M6 46 Q35 33 64 47 Q93 33 122 46 L122 101 Q93 88 64 102 Q35 88 6 101 Z" fill="url(#{uid}-cover)"/>
    <path class="{pop}"{d(0.35)} d="M12 42 Q38 30 64 44 L64 94 Q38 82 12 92 Z" fill="#fbf7ec"/>
    <path class="{pop}"{d(0.45)} d="M116 42 Q90 30 64 44 L64 94 Q90 82 116 92 Z" fill="#f1e7cf"/>
    <path class="{draw}" pathLength="1"{d(0.0)} d="M12 42 Q38 30 64 44 Q90 30 116 42 L116 92 Q90 82 64 94 Q38 82 12 92 Z" fill="none" stroke="#2a2118" stroke-width="2.2" stroke-linejoin="round"/>
    <path class="{draw}" pathLength="1"{d(0.3)} d="M64 44 L64 94" stroke="#2a2118" stroke-opacity=".45" stroke-width="2" fill="none"/>
    <g class="{pop}"{d(0.7)} fill="none" stroke="#c9b88f" stroke-width="2.6" stroke-linecap="round">
      <path d="M21 56 Q37 50 55 59"/><path d="M21 66 Q37 60 55 69"/><path d="M21 76 Q37 70 55 79"/>
      <path d="M73 59 Q90 50 107 56"/><path d="M73 69 Q90 60 107 66"/>
    </g>
    <path class="{pop} sl-ribbon"{d(0.9)} d="M26 33 L26 64 L33 57 L40 64 L40 36 Z" fill="#7b2d2f"/>
    <circle class="{draw}" pathLength="1"{d(1.0)} cx="80" cy="67" r="25" fill="none" stroke="url(#{uid}-brass)" stroke-width="6.5"/>
    <circle class="{pop}"{d(1.2)} cx="80" cy="67" r="22" fill="url(#{uid}-glass)"/>
    <g class="{pop}"{d(1.35)} fill="none" stroke="#1f4b3f" stroke-width="4.2" stroke-linecap="round"><path d="M65 62 H92"/><path d="M65 72 H87"/></g>
    <path class="{draw}" pathLength="1"{d(1.25)} d="M98.5 85 L117 104" stroke="url(#{uid}-brass)" stroke-width="9.5" stroke-linecap="round" fill="none"/>
    <path class="{pop}"{d(1.5)} d="M66 58 A17 17 0 0 1 77 50" stroke="#fff" stroke-width="3.2" stroke-linecap="round" fill="none" opacity=".9"/>
    </svg>""")


def logo_asset_svg(with_text: bool) -> str:
    """Static standalone SVG files for st.logo / favicon (uses Georgia: webfonts cannot load inside <img>)."""
    mark = logo_mark("a").replace('<svg class="sl-logo" viewBox="0 0 128 128"', '<svg x="0" y="0" width="128" height="128" viewBox="0 0 128 128"', 1)
    if not with_text:
        return '<?xml version="1.0" encoding="UTF-8"?>\n' + mark.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace('xmlns="http://www.w3.org/2000/svg" xmlns=', "xmlns=")
    text = (
        '<text x="146" y="86" font-family="Playfair Display, Georgia, Times New Roman, serif" font-weight="800" font-size="62" fill="#1f4b3f">Study'
        '<tspan fill="#b8904f" font-style="italic">Lens</tspan></text>'
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 128">'
        + mark.replace('<svg x="0"', "<svg x=\"0\"", 1).replace(' xmlns="http://www.w3.org/2000/svg"', "", 1)
        + text
        + "</svg>"
    )


# --------------------------------------------------------------------------- hero bookshelf
def bookshelf_svg(uid: str = "bs", seed: int = 11) -> str:
    rnd = random.Random(seed)
    W, H = 560, 480
    out: list[str] = []
    out.append(f"""
    <defs>
      <linearGradient id="{uid}-wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6b4429"/><stop offset=".5" stop-color="#4a2c1d"/><stop offset="1" stop-color="#6b4429"/></linearGradient>
      <linearGradient id="{uid}-plank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a36"/><stop offset="1" stop-color="#4a2c1d"/></linearGradient>
      <linearGradient id="{uid}-back" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a10"/><stop offset="1" stop-color="#1b110a"/></linearGradient>
      <linearGradient id="{uid}-brass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ecd29a"/><stop offset="1" stop-color="#8d6a31"/></linearGradient>
      <radialGradient id="{uid}-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
      <radialGradient id="{uid}-glass" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#f6efe0" stop-opacity=".18"/></radialGradient>
    </defs>
    <rect x="6" y="30" width="548" height="446" rx="16" fill="url(#{uid}-wood)"/>
    <rect x="26" y="52" width="508" height="404" rx="6" fill="url(#{uid}-back)"/>
    <rect x="150" y="8" width="260" height="34" rx="8" fill="url(#{uid}-plank)"/>
    <text x="280" y="31" text-anchor="middle" font-family="var(--type)" font-size="15" letter-spacing="5" fill="#ecd29a">THE STACKS</text>""")
    baselines = [158, 280, 402]
    for si, base in enumerate(baselines):
        x = 40.0
        while x < 500:
            w = rnd.randint(15, 29)
            h = rnd.randint(66, 106)
            col = rnd.choice(BOOK_COLORS)
            cls = ""
            if si == 1 and 200 < x < 260 and "pull" not in "".join(out[-3:]):
                cls = ' class="sl-pull"'
            band = f'<rect x="{x:.1f}" y="{base - h + 9}" width="{w}" height="3" fill="#ecd29a" opacity=".75"/><rect x="{x:.1f}" y="{base - h + 15}" width="{w}" height="1.6" fill="#ecd29a" opacity=".5"/>'
            label = f'<rect x="{x + 4:.1f}" y="{base - h / 2 - 8:.1f}" width="{w - 8}" height="16" rx="1.5" fill="#f6efe0" opacity=".82"/>' if rnd.random() < 0.45 and w > 19 else ""
            out.append(
                f'<g{cls}><rect x="{x:.1f}" y="{base - h}" width="{w}" height="{h}" rx="2" fill="{col}"/>'
                f'<rect x="{x:.1f}" y="{base - h}" width="3" height="{h}" fill="#fff" opacity=".13"/>'
                f'<rect x="{x + w - 3:.1f}" y="{base - h}" width="3" height="{h}" fill="#000" opacity=".2"/>{band}{label}</g>'
            )
            x += w + rnd.choice((0.5, 1, 1, 2, 3))
            if si != 1 and x > 420 and rnd.random() < 0.5:  # a leaning book ends the row
                lw, lh = 20, rnd.randint(70, 96)
                out.append(
                    f'<g transform="rotate(-16 {x + lw + 6:.1f} {base})"><rect x="{x + 6:.1f}" y="{base - lh}" width="{lw}" height="{lh}" rx="2" fill="{rnd.choice(BOOK_COLORS)}"/>'
                    f'<rect x="{x + 6:.1f}" y="{base - lh + 10}" width="{lw}" height="3" fill="#ecd29a" opacity=".75"/></g>'
                )
                break
        out.append(f'<rect x="26" y="{base}" width="508" height="15" fill="url(#{uid}-plank)"/><rect x="26" y="{base + 15}" width="508" height="5" fill="#000" opacity=".28"/>')
    # a little plant on the top shelf, hourglass on the middle
    out.append(
        '<g class="sl-sway" style="transform-origin:505px 158px"><path d="M497 158 h16 l-3 -16 h-10 z" fill="#a67c52"/>'
        '<path d="M505 142 C490 128 486 112 494 102 C500 114 504 122 505 142" fill="#4f6b3a"/><path d="M505 142 C520 130 528 114 518 98 C510 112 506 124 505 142" fill="#2f6b58"/></g>'
    )
    # hanging lamp + glow
    out.append(
        f'<circle class="sl-glow" cx="280" cy="94" r="64" fill="url(#{uid}-glow)"/>'
        '<line x1="280" y1="42" x2="280" y2="76" stroke="#ecd29a" stroke-width="2"/>'
        f'<path d="M262 96 Q262 76 280 76 Q298 76 298 96 Z" fill="url(#{uid}-brass)"/><ellipse cx="280" cy="97" rx="14" ry="3.2" fill="#ffd98a"/>'
    )
    # scanning lens moving along the middle shelf
    out.append(
        f'<g class="sl-scan"><circle cx="0" cy="0" r="30" fill="url(#{uid}-glass)" stroke="url(#{uid}-brass)" stroke-width="7"/>'
        f'<path d="M22 22 L44 44" stroke="url(#{uid}-brass)" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M-17 -10 A20 20 0 0 1 -5 -22" stroke="#fff" stroke-width="3.5" stroke-linecap="round" fill="none" opacity=".9"/></g>'
    )
    return flat(f'<svg class="sl-bookshelf" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="An animated bookshelf being scanned by a magnifying lens">' + "".join(out) + "</svg>")


def book_edge_svg(fill: str = "#f6efe0", seed: int = 5, height: int = 70) -> str:
    """A skyline of book tops, used as the divider at the bottom of the hero."""
    rnd = random.Random(seed)
    parts, x = [], 0
    while x < 1440:
        w = rnd.randint(18, 40)
        h = rnd.randint(14, height - 6)
        parts.append(f'<rect x="{x}" y="{height - h}" width="{w}" height="{h + 2}" rx="2"/>')
        x += w + rnd.choice((0, 1, 2))
    return f'<svg class="sl-edge" viewBox="0 0 1440 {height}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g fill="{fill}">{"".join(parts)}</g></svg>'


def motes_html(n: int = 16, seed: int = 3) -> str:
    rnd = random.Random(seed)
    items = "".join(
        f'<i style="--x:{rnd.randint(2, 98)}%;--s:{rnd.choice((3, 4, 5, 6))}px;--t:{rnd.randint(12, 24)}s;--d:-{rnd.randint(0, 20)}s"></i>' for _ in range(n)
    )
    return f'<div class="sl-motes" aria-hidden="true">{items}</div>'


# --------------------------------------------------------------------------- small icons
_ICONS = {
    "quote": '<path d="M7 7h4v5c0 3-2 5-4 5M15 7h4v5c0 3-2 5-4 5"/>',
    "venn": '<circle cx="9" cy="12" r="5.5"/><circle cx="15" cy="12" r="5.5"/>',
    "rank": '<path d="M5 19V12M10 19V7M15 19V10M20 19V4"/><path d="M4 21h17"/>',
    "shield": '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "cards": '<rect x="4" y="7" width="12" height="13" rx="2"/><path d="M8 4h10a2 2 0 0 1 2 2v11"/>',
    "lang": '<path d="M4 6h9M8.5 4v2M6 6c1 4 3 6 6 8M12 6c-1 4-3 6-7 8"/><path d="M13 20l4-10 4 10M14.5 17h5"/>',
    "books": '<rect x="4" y="5" width="4" height="15" rx="1"/><rect x="9.5" y="3" width="4" height="17" rx="1"/><path d="M16 8l3.5-1 3 12-3.5 1z"/>',
    "drawer": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 12h18"/><rect x="9" y="8" width="6" height="2.5" rx=".5"/><rect x="9" y="14.5" width="6" height="2.5" rx=".5"/>',
    "lens": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "podium": '<path d="M3 20h18M4 20v-7h5v7M9.5 20V8h5v12M15 20v-9h5v9"/>',
    "stamp": '<circle cx="12" cy="12" r="8.5"/><path d="M8 12.5l3 3 5-6"/>',
    "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8.5l6 3.5-6 3.5z"/>',
    "file": '<path d="M6 3h8l5 5v13H6z"/><path d="M14 3v5h5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "slides": '<rect x="3" y="5" width="18" height="12" rx="1.5"/><path d="M12 17v4M8 21h8"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "text": '<path d="M5 6h14M5 11h14M5 16h9"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "book": '<path d="M4 5.5C7 4 10 4.3 12 6c2-1.7 5-2 8-.5V19c-3-1.5-6-1.2-8 .5-2-1.7-5-2-8-.5z"/><path d="M12 6v13.5"/>',
}


def icon(name: str, size: int = 28, cls: str = "sl-ico") -> str:
    body = _ICONS[name]
    return (
        f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
    )


def social_icon(name: str, size: int = 20) -> str:
    paths = {
        "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
        "linkedin": "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
    }
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{paths[name]}"/></svg>'


# --------------------------------------------------------------------------- diagrams
def _station_icon(name: str) -> str:
    # drawn in a 24x24 box, scaled/centered by the caller
    return f'<g fill="none" stroke="#ecd29a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{_ICONS[name]}</g>'


def pipeline_svg(uid: str = "pl") -> str:
    steps = [
        ("Shelve", "Parse PDFs, slides,", "video & web pages", "books"),
        ("Index", "Embed every passage", "into Qdrant", "drawer"),
        ("Search", "Vectors + BM25,", "fused with RRF", "lens"),
        ("Re-rank", "A cross-encoder keeps", "the best six", "podium"),
        ("Cite", "Answer with [n] chips,", "then fact-check them", "stamp"),
    ]
    parts = [f'<defs><linearGradient id="{uid}-ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ecd29a"/><stop offset="1" stop-color="#8d6a31"/></linearGradient></defs>']
    for i, (title, l1, l2, ic) in enumerate(steps):
        cx, cy = 100 + i * 200, 100
        if i < len(steps) - 1:
            x1, x2 = cx + 52, cx + 200 - 52
            parts.append(f'<path class="sl-flow" d="M{x1} {cy} H{x2}" stroke="#d9b877" stroke-width="2.4" fill="none" stroke-dasharray="6 8" stroke-linecap="round"/>')
            parts.append(f'<path d="M{x2 + 2} {cy} l-8 -6 v12 z" fill="#d9b877"/>')
        parts.append(
            f'<g class="sl-station" style="--i:{i}"><circle cx="{cx}" cy="{cy}" r="48" fill="#173a31" stroke="url(#{uid}-ring)" stroke-width="3"/>'
            f'<circle class="sl-ping" cx="{cx}" cy="{cy}" r="48" fill="none" stroke="#d9b877" stroke-width="2"/>'
            f'<g transform="translate({cx - 21} {cy - 21}) scale(1.75)">{_station_icon(ic)}</g>'
            f'<circle cx="{cx - 38}" cy="{cy - 38}" r="13" fill="#7b2d2f" stroke="#f6efe0" stroke-width="2"/>'
            f'<text x="{cx - 38}" y="{cy - 33.5}" text-anchor="middle" font-family="var(--type)" font-size="14" fill="#f6efe0">{i + 1}</text>'
            f'<text x="{cx}" y="{cy + 82}" text-anchor="middle" font-family="var(--display)" font-weight="700" font-size="24" fill="#f6efe0">{title}</text>'
            f'<text x="{cx}" y="{cy + 108}" text-anchor="middle" font-family="var(--body)" font-size="14.5" fill="#d9c9a6">{esc(l1)}</text>'
            f'<text x="{cx}" y="{cy + 127}" text-anchor="middle" font-family="var(--body)" font-size="14.5" fill="#d9c9a6">{esc(l2)}</text></g>'
        )
    return flat(f'<svg class="sl-pipeline" viewBox="0 0 1000 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Pipeline: shelve, index, search, re-rank, cite">' + "".join(parts) + "</svg>")


def flow_lanes_svg(uid: str = "fl") -> str:
    """Two-lane architecture diagram: ingestion (once per source) and query (every question), joined by Qdrant."""
    W, H, bh, bw = 1100, 372, 58, 142
    p: list[str] = []

    def box(x, y, title, sub, tone="paper"):
        fill, stroke, tc, sc = {"paper": ("#fbf7ec", "#b8904f", "#1f4b3f", "#6b5a43"), "green": ("#1f4b3f", "#d9b877", "#f6efe0", "#d9c9a6"), "ox": ("#7b2d2f", "#d9b877", "#f6efe0", "#ecd9c6")}[tone]
        p.append(
            f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + bw / 2}" y="{y + 25}" text-anchor="middle" font-family="var(--display)" font-weight="700" font-size="16.5" fill="{tc}">{esc(title)}</text>'
            f'<text x="{x + bw / 2}" y="{y + 44}" text-anchor="middle" font-family="var(--body)" font-size="12.2" fill="{sc}">{esc(sub)}</text>'
        )

    def arrow(x1, y1, x2, y2, vertical=False):
        p.append(f'<path class="sl-flow2" d="M{x1} {y1} L{x2} {y2}" stroke="#8d6a31" stroke-width="2.2" stroke-dasharray="5 7" fill="none" stroke-linecap="round"/>')
        head = f"M{x2} {y2 + 2} l-6 -9 h12 z" if vertical and y2 > y1 else (f"M{x2} {y2 - 2} l-6 9 h12 z" if vertical else f"M{x2 + 2} {y2} l-9 -6 v12 z")
        p.append(f'<path d="{head}" fill="#8d6a31"/>')

    p.append(f'<text x="20" y="26" font-family="var(--type)" font-size="13" letter-spacing="3" fill="#7b2d2f">INGEST · ONCE PER SOURCE</text>')
    ing = [("Source", "PDF · PPTX · video · web"), ("Parse", "text + page / timestamps"), ("Chunk", "page-aware · 45 s windows"), ("Embed", "bge-small · 384-d")]
    for i, (t, s) in enumerate(ing):
        x = 20 + i * 180
        box(x, 38, t, s, "green" if i == 3 else "paper")
        if i < 3:
            arrow(x + bw + 3, 67, x + 180 - 4, 67)
    # qdrant cylinder under "Embed"
    cx = 20 + 3 * 180 + bw / 2
    p.append(
        f'<path d="M{cx - 62} 150 v54 a62 15 0 0 0 124 0 v-54" fill="#173a31" stroke="#d9b877" stroke-width="2"/>'
        f'<ellipse cx="{cx}" cy="150" rx="62" ry="15" fill="#2f6b58" stroke="#d9b877" stroke-width="2"/>'
        f'<text x="{cx}" y="184" text-anchor="middle" font-family="var(--display)" font-weight="700" font-size="17" fill="#f6efe0">Qdrant index</text>'
        f'<text x="{cx}" y="203" text-anchor="middle" font-family="var(--body)" font-size="12" fill="#d9c9a6">vectors + payloads</text>'
    )
    arrow(cx, 100, cx, 133, vertical=True)
    p.append(f'<text x="20" y="246" font-family="var(--type)" font-size="13" letter-spacing="3" fill="#7b2d2f">QUERY · EVERY QUESTION</text>')
    qry = [
        ("Question", "plus chat history", "paper"),
        ("Rewrite", "stand-alone query", "paper"),
        ("Embed query", "same model", "paper"),
        ("Hybrid search", "vector + BM25 → RRF", "green"),
        ("Re-rank", "cross-encoder → top 6", "paper"),
        ("Cited answer", "[n] chips · verified", "ox"),
    ]
    for i, (t, s, tone) in enumerate(qry):
        x = 20 + i * 180
        box(x, 258, t, s, tone)
        if i < 5:
            arrow(x + bw + 3, 287, x + 180 - 4, 287)
    arrow(cx, 256, cx, 222, vertical=False)
    p.append(f'<text x="{cx + 76}" y="238" font-family="var(--type)" font-size="12" fill="#6b5a43">top 30 each</text>')
    p.append(f'<text x="{20 + 5 * 180 + bw / 2}" y="346" text-anchor="middle" font-family="var(--body)" font-style="italic" font-size="13" fill="#6b5a43">or “not in your sources”</text>')
    return flat(f'<svg class="sl-lanes" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Architecture: ingestion lane and query lane joined by the Qdrant index">' + "".join(p) + "</svg>")


def barcode_svg(seed: int = 9, w: int = 170, h: int = 34) -> str:
    rnd = random.Random(seed)
    x, bars = 0, []
    while x < w:
        bw = rnd.choice((1, 1, 2, 3))
        bars.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>')
        x += bw + rnd.choice((1, 2, 2, 3))
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="#2a2118" aria-hidden="true">{"".join(bars)}</svg>'
