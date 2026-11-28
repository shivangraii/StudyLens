# StudyLens - multimodal study notebook (NotebookLM-style)

Ask questions across **YouTube lectures, PDFs, slides, audio and web pages** and get answers with
**verifiable citations**: page numbers for documents, clickable timestamps for videos.
A multi-page Streamlit website with a library theme: animated intro, landing page, Reading Room, How it works, About.

Built by [Shivang Rai](https://www.linkedin.com/in/shivangraii) - [GitHub](https://github.com/shivangraii)

Stack: Python, Streamlit, Qdrant, fastembed (ONNX BGE), BM25, cross-encoder rerank, faster-whisper, OpenAI-compatible LLM (Groq).

## How it works

```
INGEST (once per source)                         QUERY (every question)
 PDF / PPTX / web / YouTube / audio              question (+ chat history)
        |  parsers                                      | condense follow-ups (LLM)
        v                                               v
 text + page / timestamps                        vector search (Qdrant) + BM25
        |  chunker (page-aware / time-window)            | Reciprocal Rank Fusion
        v                                               v
 embeddings (bge) --> Qdrant                     cross-encoder rerank -> top 6
                                                        |
                                                        v
                                                LLM answers ONLY from passages, cites [n]
                                                        |
                                                        v
                                                optional citation verification (LLM judge)
                                                        |
                                                        v
                                                UI: answer + evidence + video at timestamp
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate   (use Python 3.12)
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env                                    # LLM_API_KEY (+ optional QDRANT_URL / QDRANT_API_KEY)
streamlit run app.py
```

Alternatively copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` (git-ignored).
No-download smoke test: `EMBED_MODEL=hashing ENABLE_RERANKER=0 python -m pytest -q`

## Project layout

| Path | Role |
|---|---|
| `app.py` | Streamlit entry: theme, intro splash, top navigation |
| `views/` | Pages: `home`, `reading_room` (shelves, ingest, chat, studio), `how_it_works`, `about` |
| `ui/` | `theme.py` (library CSS + animations), `graphics.py` (SVGs), `components.py`, `state.py` |
| `studylens/engine.py` | Orchestrator: `add_*`, `retrieve`, `ask`, `summarize/quiz/flashcards` |
| `studylens/config.py` | All settings via env vars |
| `studylens/ingestion/` | `pdf_parser`, `web_parser`, `video_parser` (captions -> whisper fallback), `chunker` |
| `studylens/retrieval/` | `embedder`, `store` (Qdrant), `bm25`, `hybrid` (RRF), `reranker` |
| `studylens/generation/` | `llm` client, `prompts`, `answerer` (cited answers), `citation_check`, `studio` |
| `eval/` | dataset builder, retrieval metrics, ablations, answer-quality eval |
| `scripts/ingest_samples.py` | pre-index demo notebooks from a manifest |
| `tests/` | chunker, RRF/BM25, citation parsing, end-to-end smoke test |

## Evaluation (fill in your numbers)

See `eval/README.md`. Paste results here:

| Config | Recall@5 | MRR |
|---|---|---|
| vector only | | |
| BM25 only | | |
| hybrid | | |
| hybrid + rerank | | |

| Metric | Value |
|---|---|
| Citation hit rate | |
| Faithfulness (LLM-judge) | |
| Refusal accuracy (unanswerable) | |
| Median latency | |

## Deploy on Streamlit Community Cloud (free live demo)

The free tier has ~2.7 GB RAM and an ephemeral disk, so: no torch (embeddings and reranker run on ONNX via fastembed) and the index lives in **Qdrant Cloud**.

1. cloud.qdrant.io -> free cluster -> copy the URL and an API key.
2. Locally, set `QDRANT_URL` / `QDRANT_API_KEY` in `.env`, then pre-index your demo shelves into the cloud
   (`python -m scripts.ingest_samples samples/manifest.json`, or use the Reading Room locally). YouTube works best from your own laptop.
3. Push this folder to a **public GitHub repo** (secrets are git-ignored; never commit keys).
4. share.streamlit.io -> New app -> pick repo, branch `main`, main file `app.py` -> Advanced settings -> **Python 3.12**.
5. Paste into the Secrets box:
   ```toml
   LLM_API_KEY = "gsk_..."          # use a separate Groq key just for the demo
   LLM_BASE_URL = "https://api.groq.com/openai/v1"
   LLM_MODEL = "openai/gpt-oss-120b"
   QDRANT_URL = "https://xxxx.cloud.qdrant.io:6333"
   QDRANT_API_KEY = "..."
   DEMO_MODE = "1"                  # read-only visitors: hides add / delete
   MAX_QUESTIONS = "25"             # per-visit cap protecting your API quota
   ```
6. Deploy, open the link once to wake it (free apps sleep when idle), and put it on your resume.

The embedding model must be the same at ingest and query time (default `BAAI/bge-small-en-v1.5`, 384-d).

## Known limitations (keep this section - honesty reads well)

- Scanned PDFs need OCR first. Slide *images* are not embedded (text + notes only).
- Whisper on free CPU is slow for long videos; prefer captions or pre-indexing.
- Citation verification is an LLM judge, so it has its own error rate.
- Answers are not streamed; each question shows a loader until the full cited answer arrives.

## Roadmap ideas

SigLIP embeddings for slide frames, source on/off toggles, streaming answers, Hindi (`BAAI/bge-m3`), audio overview (TTS).
