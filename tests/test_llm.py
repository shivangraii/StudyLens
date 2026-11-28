from types import SimpleNamespace

from studylens.generation.llm import REASONING_MIN_TOKENS, LLM, is_reasoning_model


class _Completions:
    def __init__(self):
        self.calls = []

    def create(self, **kw):
        self.calls.append(kw)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="ok"))])


def _llm(model):
    llm = LLM("k", "http://x", model)
    comp = _Completions()
    llm._client = SimpleNamespace(chat=SimpleNamespace(completions=comp))
    return llm, comp


def test_reasoning_model_gets_headroom_and_low_effort():
    assert is_reasoning_model("openai/gpt-oss-120b") and not is_reasoning_model("llama-3.1-8b-instant")
    llm, comp = _llm("openai/gpt-oss-120b")
    assert llm.chat([{"role": "user", "content": "hi"}], max_tokens=150) == "ok"
    kw = comp.calls[0]
    assert kw["max_tokens"] == REASONING_MIN_TOKENS and kw["extra_body"] == {"reasoning_effort": "low"}


def test_normal_model_untouched():
    llm, comp = _llm("llama-3.1-8b-instant")
    llm.chat([{"role": "user", "content": "hi"}], max_tokens=150)
    kw = comp.calls[0]
    assert kw["max_tokens"] == 150 and "extra_body" not in kw
