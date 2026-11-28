"""Reading Room: choose a shelf, add sources, ask cited questions, use the Study Studio."""
from __future__ import annotations

import tempfile
from pathlib import Path

import streamlit as st

from studylens.schemas import Chunk, fmt_ts
from ui import components as C
from ui import graphics as G
from ui.components import md
from ui.state import cfg, get_engine

ASSETS = Path(__file__).resolve().parent.parent / "assets"
AV_USER, AV_BOT = str(ASSETS / "avatar_user.png"), str(ASSETS / "avatar_librarian.png")
FILE_TYPES = ["pdf", "pptx", "txt", "md", "mp3", "wav", "m4a", "mp4", "mkv", "webm", "ogg", "flac", "mov"]
SUGGESTIONS = ["Summarise the main ideas across my sources", "Which source explains this topic best, and where?", "What are the key terms I should know?"]

CFG = cfg()
DEMO = CFG.demo_mode
ss = st.session_state
ss.setdefault("chats", {})
ss.setdefault("studio", {})
ss.setdefault("uploader_n", 0)
ss.setdefault("asked", 0)

md(C.banner("The Reading Room", "Ask your shelf anything", "Pick a shelf, add sources, and every answer comes back with the page or the timestamp it came from."))

try:
    engine = get_engine()
except Exception as exc:  # misconfigured keys, locked local Qdrant, ...
    st.error(f"The library could not open: {exc}")
    st.stop()

if flash := ss.pop("flash", None):
    st.success(flash, icon=":material/check_circle:")

nbs = engine.list_notebooks()
left, right = st.columns([1, 1.75], gap="large")

# ============================================================================ LEFT: shelf + sources
with left:
    md(C.section_title("books", "Your shelf"))
    nb_id = None
    if nbs:
        ids = list(nbs)
        cur = ss.get("nb_id") if ss.get("nb_id") in ids else ids[0]
        nb_id = st.selectbox("Choose a shelf", ids, index=ids.index(cur), format_func=lambda i: nbs[i]["name"], label_visibility="collapsed", key="nb_select")
        ss["nb_id"] = nb_id
    elif DEMO:
        md(C.empty_state("books", "The shelves are being stocked", "This demo has no notebooks yet. Check back soon."))
    else:
        md(C.empty_state("books", "Start your first shelf", "Create a shelf below, then add a PDF, a YouTube lecture or a web page."))

    if not DEMO:
        with st.popover("＋ New shelf", width="stretch"):
            new_name = st.text_input("Shelf name", placeholder="e.g. Machine Learning", key="new_shelf_name")
            if st.button("Create shelf", type="primary", key="create_shelf"):
                ss["nb_id"] = engine.create_notebook(new_name or "Untitled shelf")
                ss["flash"] = "New shelf created. Add your first source."
                st.rerun()

    sources = engine.list_sources(nb_id) if nb_id else []
    if nb_id:
        md(C.spines(sources))

    if nb_id and not DEMO:
        md(C.section_title("up", "Add to the shelf"))
        t_file, t_yt, t_web, t_txt = st.tabs(["File", "YouTube", "Web page", "Notes"])

        def run_ingest(label, fn):
            with st.status(label, expanded=True) as status:
                try:
                    msg = fn()
                except Exception as exc:
                    status.update(label="Could not shelve that", state="error")
                    st.error(str(exc))
                    return
                status.update(label=msg, state="complete")
            ss["flash"] = msg
            st.rerun()

        with t_file:
            up = st.file_uploader("File", type=FILE_TYPES, key=f"up_{ss['uploader_n']}", label_visibility="collapsed", help="PDF, slides, audio, video, text. Audio and video are transcribed with Whisper.")
            if st.button("Shelve this file", type="primary", disabled=up is None, key="add_file"):
                def _file():
                    with tempfile.TemporaryDirectory() as tmp:
                        path = Path(tmp) / Path(up.name).name
                        path.write_bytes(up.getbuffer())
                        st.write("Reading, chunking and indexing…")
                        name, n = engine.add_file(nb_id, str(path))
                    ss["uploader_n"] += 1
                    return f"Shelved {name} · {n} passages"

                run_ingest("Shelving file…", _file)
        with t_yt:
            url = st.text_input("YouTube link", placeholder="https://www.youtube.com/watch?v=…", key="yt_url")
            if st.button("Shelve this video", type="primary", disabled=not url.strip(), key="add_yt"):
                def _yt():
                    st.write("Fetching captions (falls back to Whisper)…")
                    title, n, how = engine.add_youtube(nb_id, url.strip())
                    return f"Shelved “{title}” · {n} passages · via {how}"

                run_ingest("Shelving video…", _yt)
        with t_web:
            wurl = st.text_input("Article link", placeholder="https://en.wikipedia.org/wiki/…", key="web_url")
            if st.button("Shelve this page", type="primary", disabled=not wurl.strip(), key="add_web"):
                def _web():
                    title, n = engine.add_web(nb_id, wurl.strip())
                    return f"Shelved “{title}” · {n} passages"

                run_ingest("Shelving page…", _web)
        with t_txt:
            nname = st.text_input("Title", placeholder="My lecture notes", key="note_title")
            ntext = st.text_area("Paste text", height=140, key="note_text", placeholder="Paste notes, an abstract, a transcript…")
            if st.button("Shelve these notes", type="primary", disabled=not ntext.strip(), key="add_txt"):
                run_ingest("Shelving notes…", lambda: f"Shelved notes · {engine.add_text(nb_id, nname.strip() or 'Pasted notes', ntext)} passages")

        if sources:
            with st.expander("Remove a volume or this shelf"):
                for s in sources:
                    c1, c2 = st.columns([4, 1], vertical_alignment="center")
                    c1.markdown(f"**{s['name']}**  \n<span style='color:#8a7a62;font-size:.85rem'>{C.TYPE_LABEL.get(s['type'], s['type'])} · {s['chunks']} passages</span>", unsafe_allow_html=True)
                    if c2.button("Remove", key=f"rm_{s['source_id']}"):
                        engine.delete_source(nb_id, s["source_id"])
                        ss["flash"] = f"Removed {s['name']}"
                        st.rerun()
                st.divider()
                sure = st.checkbox("Delete the whole shelf (cannot be undone)", key=f"sure_{nb_id}")
                if st.button("Delete shelf", disabled=not sure, key="del_nb"):
                    engine.delete_notebook(nb_id)
                    ss["chats"].pop(nb_id, None)
                    ss.pop("nb_id", None)
                    st.rerun()
    elif nb_id and DEMO:
        md(f'<div class="sl-paper" style="font-size:.95rem">This is a read-only demo shelf. To stock your own, clone the project from <a href="{G.GITHUB_URL}" target="_blank" rel="noopener">GitHub</a> and run it with your own keys.</div>')

# ============================================================================ RIGHT: ask + studio
with right:
    if not nb_id:
        md(C.empty_state("book", "Nothing to read yet", "Choose or create a shelf to begin."))
        st.stop()

    tab_ask, tab_studio = st.tabs(["Ask the librarian", "Study Studio"])

    # --------------------------------------------------------------- ASK
    with tab_ask:
        turns = ss["chats"].setdefault(nb_id, [])
        limit = CFG.max_questions
        out_of_questions = bool(limit) and ss["asked"] >= limit

        def render_turn(t: dict) -> None:
            with st.chat_message("user", avatar=AV_USER):
                st.markdown(t["q"])
            with st.chat_message("assistant", avatar=AV_BOT):
                cites = t["cites"]
                st.markdown(C.with_chips(t["text"], {c["n"] for c in cites}), unsafe_allow_html=True)
                for c in cites:
                    chunk = Chunk.from_payload(c["payload"])
                    loc = chunk.location_label()
                    with st.expander(f"[{c['n']}]  {chunk.source_name}" + (f"  ·  {loc}" if loc else "")):
                        md(C.catalog_card(chunk, c["n"]))
                        if chunk.source_type == "video" and chunk.url and chunk.start_ts is not None:
                            if st.toggle(f"▶ Play from {fmt_ts(chunk.start_ts)}", key=f"play_{nb_id}_{t['id']}_{c['n']}"):
                                st.video(chunk.url, start_time=int(chunk.start_ts))
                v = t.get("verif")
                bits = []
                if v and v.get("score") is not None:
                    bits.append(C.seal(v["score"]))
                if t.get("latency"):
                    bits.append(f'<span style="font:.78rem var(--type);color:#8a7a62;margin-left:.6rem">answered in {t["latency"]:.1f}s</span>')
                if bits:
                    md("<div style='margin-top:.6rem'>" + "".join(bits) + "</div>")
                if v and v.get("details"):
                    bad = [d["sentence"] for d in v["details"] if not d["supported"]]
                    if bad:
                        st.caption("Possibly unsupported: " + " · ".join(f"“{b}”" for b in bad))

        if not turns:
            md(C.empty_state("book", "Ask your first question", "Try one of these, or type your own below."))
            cols = st.columns(len(SUGGESTIONS))
            for col, text in zip(cols, SUGGESTIONS):
                if col.button(text, key=f"sg_{hash(text)}", width="stretch", disabled=out_of_questions):
                    ss["pending_q"] = text
                    st.rerun()
        for t in turns:
            render_turn(t)

        with st.popover("Search settings", icon=":material/tune:"):
            hybrid = st.toggle("Hybrid search (vector + BM25)", value=True, key="opt_hybrid")
            rerank = st.toggle("Cross-encoder re-ranking", value=engine.reranker is not None, disabled=engine.reranker is None, key="opt_rerank")
            verify = st.toggle("Verify citations (one extra LLM call)", value=True, key="opt_verify")
        if limit:
            st.caption(f"Questions left this visit: {max(limit - ss['asked'], 0)}")

        prompt = st.chat_input("Ask the librarian about this shelf…", key=f"chat_{nb_id}", disabled=out_of_questions or not sources)
        question = prompt or ss.pop("pending_q", None)
        if out_of_questions:
            st.info("You have used this visit's questions. Refresh the page for a new visit, or run StudyLens yourself to ask without limits.")
        if question and not sources:
            st.warning("Add at least one source to this shelf first.")
        elif question:
            with st.chat_message("user", avatar=AV_USER):
                st.markdown(question)
            with st.chat_message("assistant", avatar=AV_BOT):
                slot = st.empty()
                slot.markdown(C.loader("The librarian is checking the stacks…"), unsafe_allow_html=True)
                try:
                    ans = engine.ask(
                        nb_id, question, [{"q": t["q"], "a": t["text"]} for t in turns],
                        use_bm25=hybrid, use_rerank=rerank, verify=verify,
                    )
                except Exception as exc:
                    slot.empty()
                    st.error(f"The librarian hit a problem: {exc}")
                else:
                    ss["asked"] += 1
                    turns.append({
                        "id": len(turns), "q": question, "text": ans.text, "found": ans.found,
                        "cites": [{"n": c.n, "payload": c.chunk.to_payload()} for c in ans.citations],
                        "verif": ans.verification, "latency": ans.latency.get("total"),
                    })
                    st.rerun()
        if turns and st.button("Clear conversation", key="clear_chat"):
            ss["chats"][nb_id] = []
            st.rerun()

    # --------------------------------------------------------------- STUDIO
    with tab_studio:
        if not sources:
            md(C.empty_state("cards", "The Studio needs material", "Add a source to this shelf, then come back for a summary, quiz or flash-cards."))
        else:
            kind = st.segmented_control("Study aid", ["Summary", "Quiz", "Flashcards"], default="Summary", key="studio_kind", label_visibility="collapsed") or "Summary"
            store = ss["studio"]

            if kind == "Summary":
                md("<p class='sl-sub' style='margin-bottom:.8rem'>A short overview, the key points and the important terms, written only from this shelf.</p>")
                if st.button("Write a summary", type="primary", key="mk_sum"):
                    with st.spinner("Reading the whole shelf…"):
                        try:
                            store[(nb_id, "sum")] = engine.summarize(nb_id)
                        except Exception as exc:
                            st.error(str(exc))
                if (nb_id, "sum") in store:
                    with st.container(key="paper_summary"):
                        st.markdown(store[(nb_id, "sum")])

            elif kind == "Quiz":
                n = st.slider("Number of questions", 3, 10, 5, key="quiz_n")
                if st.button("Make a quiz", type="primary", key="mk_quiz"):
                    with st.spinner("Writing questions…"):
                        try:
                            store[(nb_id, "quiz")] = engine.quiz_items(nb_id, n)
                            ss.pop(f"quiz_done_{nb_id}", None)
                        except Exception as exc:
                            st.error(str(exc))
                items = store.get((nb_id, "quiz"))
                if items:
                    with st.form(f"quiz_form_{nb_id}"):
                        picked = []
                        for i, q in enumerate(items):
                            st.markdown(f"**{i + 1}. {q['question']}**")
                            picked.append(st.radio(f"Question {i + 1}", q["options"], index=None, key=f"qz_{nb_id}_{i}", label_visibility="collapsed"))
                        submitted = st.form_submit_button("Check my answers", type="primary")
                    if submitted:
                        score, oks = C.score_quiz(items, picked)
                        st.balloons() if score == len(items) else None
                        md(f'<div class="sl-score">{G.icon("stamp", 34)}<span>{score} / {len(items)}</span><small>correct</small></div>')
                        for i, (q, ok) in enumerate(zip(items, oks)):
                            right_ans = q["options"][int(q["answer_index"])]
                            cls = "sl-q-ok" if ok else "sl-q-bad"
                            mark = "Correct." if ok else f"Not quite. Answer: <b>{C.esc(right_ans)}</b>."
                            md(f'<div class="{cls}"><b>{i + 1}.</b> {mark} {C.esc(q.get("explanation", ""))}</div>')

            else:  # Flashcards
                n = st.slider("Number of cards", 4, 20, 10, key="card_n")
                if st.button("Make flashcards", type="primary", key="mk_cards"):
                    with st.spinner("Writing cards…"):
                        try:
                            store[(nb_id, "cards")] = engine.flashcard_items(nb_id, n)
                        except Exception as exc:
                            st.error(str(exc))
                cards = store.get((nb_id, "cards"))
                if cards:
                    md(C.flip_cards(cards))

md(C.footer())
