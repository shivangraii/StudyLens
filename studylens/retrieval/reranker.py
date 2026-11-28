from __future__ import annotations

from ..schemas import Retrieved


class Reranker:
    """Cross-encoder reranker (reads query + passage together -> more precise than embeddings).

    backend 'fastembed' = ONNX (no torch); backend 'st' = sentence-transformers CrossEncoder.
    """

    def __init__(self, model_name: str, device: str = "cpu", backend: str = "st"):
        self.model_name = model_name
        self.device = device
        self.backend = backend
        self._model = None

    def _load(self):
        if self._model is None:
            if self.backend == "fastembed":
                from fastembed.rerank.cross_encoder import TextCrossEncoder

                self._model = TextCrossEncoder(model_name=self.model_name)
            else:
                from sentence_transformers import CrossEncoder

                self._model = CrossEncoder(self.model_name, device=self.device)
        return self._model

    def _scores(self, query: str, texts: list[str]) -> list[float]:
        model = self._load()
        if self.backend == "fastembed":
            return [float(s) for s in model.rerank(query, texts)]
        return [float(s) for s in model.predict([(query, t) for t in texts])]

    def rerank(self, query: str, items: list[Retrieved], top_k: int) -> list[Retrieved]:
        if not items:
            return []
        scores = self._scores(query, [r.chunk.text for r in items])
        ranked = sorted(zip(items, scores), key=lambda x: x[1], reverse=True)
        return [Retrieved(r.chunk, float(s)) for r, s in ranked[:top_k]]
