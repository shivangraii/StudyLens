"""How StudyLens works: architecture, retrieval stages, a live RRF example, evaluation and limits."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import streamlit as st

from studylens.retrieval.hybrid import rrf
from ui import components as C
from ui import graphics as G
from ui.components import md

ROOT = Path(__file__).resolve().parent.parent

md(C.banner("How it works", "A librarian you can audit", "Two lanes: stocking the shelf once, and answering every question the same careful way. Here is every stage, with the actual numbers the code uses."))

md(f'<div class="sl-diagram">{G.flow_lanes_svg("hw")}</div>')
md('<div class="sl-rule"></div>')

# ------------------------------------------------------------------ stages
stages = [
    ("books", "1 · Parsing and chunking", "PDFs and slides are read page by page, web pages with a reader-mode extractor, and videos from their captions (Whisper when captions are missing).",
     "Documents are split into <code>350</code>-word chunks with <code>50</code> words of overlap and a chunk never crosses a page, so page citations stay exact. Transcripts are cut into <code>45 s</code> windows with <code>10 s</code> overlap, each keeping its start and end time."),
    ("drawer", "2 · Embeddings and the index", "Each chunk becomes a 384-number vector (BAAI bge-small-en-v1.5) stored in Qdrant together with its source, page and timestamp.",
     "Qdrant filters every search by notebook, so shelves never leak into each other. The same model embeds your question, with the BGE retrieval instruction prefix."),
    ("venn", "3 · Hybrid retrieval", "Vector search finds passages with similar meaning; BM25 finds passages with the same words. Each returns its top 30, and Reciprocal Rank Fusion merges them.",
     "A passage's fused score is the sum of <code>1 / (60 + rank)</code> over each list it appears in, so passages that rank well in both lists rise to the top. Try it in the live example below."),
    ("rank", "4 · Re-ranking", "A cross-encoder reads your question and each candidate together and keeps the best six.",
     "Embeddings compare a question and a passage separately; a cross-encoder reads them as one input, which is slower but much sharper, so it only runs on the fused shortlist."),
    ("quote", "5 · Cited generation", "The model may only use the six numbered passages, must tag each sentence with [n], and must answer exactly NOT_IN_SOURCES when the evidence is missing.",
     "Follow-up questions are first rewritten into stand-alone queries using the last three turns of chat, so “and why?” still finds the right passages."),
    ("shield", "6 · Citation check", "An optional judge re-reads every cited sentence against the passage it cites and shows the share that is supported.",
     "This is an LLM judge, so it has its own error rate: treat the badge as a strong signal, not a proof, and open the cards when it matters."),
]
for ic, title, short, deep in stages:
    md(f'<details class="sl-detail"><summary>{G.icon(ic, 28)}<span>{title}</span></summary><div class="in"><p style="margin:.2rem 0 .7rem;color:#2a2118">{short}</p><p style="margin:0">{deep}</p></div></details>')

# ------------------------------------------------------------------ live RRF
md('<div class="sl-rule"></div>')
md(C.head("Live example", "Reciprocal Rank Fusion, computed right now", "Two imperfect rankings go in. One better ranking comes out. This table calls the project's real <span class='sl-code'>rrf()</span> function."))
vec = ["notes · p.7", "lecture · 12:34", "paper · p.2", "wiki · intro"]
bm = ["lecture · 12:34", "notes · p.7", "notes · p.9", "paper · p.2"]
fused = rrf([vec, bm], k=60)
rows = "".join(
    f"<tr><td>{i + 1}</td><td>{C.esc(doc)}</td><td>{vec.index(doc) + 1 if doc in vec else '–'}</td><td>{bm.index(doc) + 1 if doc in bm else '–'}</td><td>{score:.4f}</td></tr>"
    for i, (doc, score) in enumerate(fused)
)
md(f'<div class="sl-paper" style="margin-top:1rem"><table class="sl-table"><tr><th>Fused rank</th><th>Passage</th><th>Vector rank</th><th>BM25 rank</th><th>RRF score</th></tr>{rows}</table></div>')

# ------------------------------------------------------------------ evaluation
md('<div class="sl-rule"></div>')
md(C.head("Measured, not assumed", "How retrieval quality is checked", "Four retrieval set-ups are compared on a hand-reviewed question set: vector only, BM25 only, hybrid, and hybrid with re-ranking."))
csv_path = ROOT / "eval" / "results" / "ablation.csv"
if csv_path.exists():
    with csv_path.open() as f:
        data = list(csv.DictReader(f))
    head_cells = "".join(f"<th>{C.esc(k)}</th>" for k in data[0])
    body = "".join("<tr>" + "".join(f"<td>{C.esc(v)}</td>" for v in r.values()) + "</tr>" for r in data)
    md(f'<div class="sl-paper" style="margin-top:1rem"><table class="sl-table"><tr>{head_cells}</tr>{body}</table></div>')
else:
    md(C.empty_state("rank", "Results appear here", "Run <span class='sl-code'>python -m eval.ablations --notebook &lt;id&gt;</span> and commit <span class='sl-code'>eval/results/ablation.csv</span>: this table fills in automatically."))
summary_path = ROOT / "eval" / "results" / "answers_summary.json"
if summary_path.exists():
    s = json.loads(summary_path.read_text())
    rows = "".join(f"<tr><td>{C.esc(k.replace('_', ' '))}</td><td>{C.esc(v)}</td></tr>" for k, v in s.items())
    md(f'<div class="sl-paper" style="margin-top:1rem"><table class="sl-table"><tr><th>Answer-quality metric</th><th>Value</th></tr>{rows}</table></div>')
md("<p class='sl-sub' style='margin-top:1rem'>Metrics: Recall@k (is the right passage in the top k?), MRR (how high is it?), citation hit rate (does a cited chunk match the gold one?), faithfulness (LLM-judged support) and refusal accuracy on questions the sources cannot answer.</p>")

# ------------------------------------------------------------------ stack + limits
md('<div class="sl-rule"></div>')
c1, c2 = st.columns(2, gap="large")
with c1:
    md(C.head("The stack", "Small, open parts"))
    md('<div class="sl-badges"><span>Python</span><span>Streamlit</span><span>Qdrant</span><span>fastembed · ONNX</span><span>BGE embeddings</span><span>BM25</span><span>Cross-encoder</span><span>faster-whisper</span><span>yt-dlp</span><span>PyMuPDF</span><span>OpenAI-compatible LLM</span></div>')
with c2:
    md(C.head("Honest limits", "What it cannot do yet"))
    md("<ul class='sl-sub' style='padding-left:1.2rem;line-height:1.9'><li>Scanned PDFs need OCR first.</li><li>Slide images are not understood, only their text and notes.</li><li>Whisper on a small CPU is slow, so long videos are best pre-indexed.</li><li>The citation check is itself a model and can be wrong.</li></ul>")

md(C.footer())
