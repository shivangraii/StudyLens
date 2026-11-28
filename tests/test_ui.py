import xml.dom.minidom as minidom
import numpy as np
import pytest

from ui import graphics as G
from ui.components import flat, with_chips


def test_chips_and_escaping():
    out = with_chips("Use <b>x</b> [1] and [2, 3] costs $5", valid={1, 2})
    assert "&lt;b&gt;" in out and "<b>" not in out
    assert out.count('class="sl-cite"') == 2
    assert r"\$5" in out
    assert "[1]" not in out


def test_unknown_citation_left_alone():
    assert "sl-cite" not in with_chips("see [9]", valid={1})


def test_flat_has_no_blank_lines():
    assert "\n\n" not in flat("<div>\n\n   <p>a</p>\n\n</div>")


@pytest.mark.parametrize("fn", [
    lambda: G.logo_mark("t"), lambda: G.bookshelf_svg(), lambda: G.pipeline_svg(),
    lambda: G.flow_lanes_svg(), lambda: G.barcode_svg(3), lambda: G.book_edge_svg("#fff"),
    lambda: G.social_icon("github"), lambda: G.social_icon("linkedin"),
])
def test_svgs_are_valid_xml(fn):
    s = fn()
    if "<svg" in s:
        start = s.index("<svg"); end = s.rindex("</svg>") + 6
        minidom.parseString(s[start:end])


def test_links_clean():
    assert G.LINKEDIN_URL == "https://www.linkedin.com/in/shivangraii"
    assert G.GITHUB_URL == "https://github.com/shivangraii"


def test_fastembedder_with_stub():
    from studylens.retrieval.embedder import FastEmbedder

    class Stub:
        def embed(self, texts, batch_size=256):
            for t in texts:
                yield np.array([len(t), 1.0, 2.0, 3.0], dtype="float32")

    fe = FastEmbedder("stub", query_prefix="q: ")
    fe._model = Stub()
    docs = fe.embed_documents(["abc", "hello"])
    assert docs.shape == (2, 4) and fe.dim == 4
    assert np.allclose(np.linalg.norm(docs, axis=1), 1.0, atol=1e-5)
    assert abs(np.linalg.norm(fe.embed_query("x")) - 1.0) < 1e-5
    assert fe.embed_documents([]).shape == (0, 4)
