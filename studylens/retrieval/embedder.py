"""Embedding models. `Embedder` = real model, `HashingEmbedder` = offline dev/test mode."""
from __future__ import annotations

import hashlib
import re

import numpy as np


class Embedder:
    def __init__(self, model_name: str, query_prefix: str = "", device: str = "cpu"):
        self.model_name = model_name
        self.device = device
        self.query_prefix = query_prefix
        self._model = None

    def _load(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(self.model_name, device=self.device)
        return self._model

    @property
    def dim(self) -> int:
        return int(self._load().get_sentence_embedding_dimension())

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        return self._load().encode(texts, batch_size=32, normalize_embeddings=True, show_progress_bar=False)

    def embed_query(self, query: str) -> list[float]:
        vec = self._load().encode(self.query_prefix + query, normalize_embeddings=True)
        return vec.tolist()


def _normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v, axis=-1, keepdims=True)
    return v / np.where(n == 0, 1, n)


class FastEmbedder:
    """ONNX embeddings via fastembed: same BGE weights, no torch (install is ~10x smaller, RAM ~5x lower)."""

    def __init__(self, model_name: str, query_prefix: str = ""):
        self.model_name = model_name
        self.query_prefix = query_prefix
        self._model = None
        self._dim = None

    def _load(self):
        if self._model is None:
            from fastembed import TextEmbedding

            self._model = TextEmbedding(model_name=self.model_name)
        return self._model

    @property
    def dim(self) -> int:
        if self._dim is None:
            self._dim = int(len(next(iter(self._load().embed(["dimension probe"])))))
        return self._dim

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        if not texts:
            return np.zeros((0, self.dim), dtype=np.float32)
        vecs = np.array(list(self._load().embed(texts, batch_size=32)), dtype=np.float32)
        return _normalize(vecs)

    def embed_query(self, query: str) -> list[float]:
        vec = np.array(next(iter(self._load().embed([self.query_prefix + query]))), dtype=np.float32)
        return _normalize(vec).tolist()


class HashingEmbedder:
    """Bag-of-words hashing vectors. No downloads; good enough to smoke-test the whole pipeline."""

    def __init__(self, dim: int = 512):
        self.dim = dim

    def _vec(self, text: str) -> np.ndarray:
        v = np.zeros(self.dim, dtype=np.float32)
        for tok in re.findall(r"\w+", text.lower()):
            h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
            v[h % self.dim] += 1.0 if (h >> 64) % 2 == 0 else -1.0
        n = np.linalg.norm(v)
        return v / n if n else v

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        return np.stack([self._vec(t) for t in texts]) if texts else np.zeros((0, self.dim), dtype=np.float32)

    def embed_query(self, query: str) -> list[float]:
        return self._vec(query).tolist()


def make_embedder(cfg):
    if cfg.embed_model.lower() == "hashing":
        return HashingEmbedder()
    if cfg.embed_backend == "fastembed":
        return FastEmbedder(cfg.embed_model, cfg.query_prefix)
    return Embedder(cfg.embed_model, cfg.query_prefix, cfg.device)
