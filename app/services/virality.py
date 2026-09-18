"""
FAISS virality tracker.

Each processed message is encoded into a sentence embedding and stored in a
persistent FAISS index. Incoming messages are compared against the index using
cosine similarity — a high score means the same health claim has circulated before.
"""
import logging
import os
import pickle
from pathlib import Path

from app.config import settings

logger = logging.getLogger(__name__)

_EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
_META_PATH = settings.faiss_index_path + ".meta"   # stores original message texts


class ViralityTracker:
    def __init__(self):
        self._index: faiss.IndexFlatIP | None = None
        self._texts: list[str] = []
        self._encoder: SentenceTransformer | None = None

    def _load_encoder(self):
        if self._encoder is None:
            from sentence_transformers import SentenceTransformer
            logger.info("Loading sentence encoder %s", _EMBED_MODEL)
            self._encoder = SentenceTransformer(_EMBED_MODEL)

    def _load_index(self):
        import faiss
        index_path = settings.faiss_index_path
        if Path(index_path).exists():
            self._index = faiss.read_index(index_path)
            with open(_META_PATH, "rb") as f:
                self._texts = pickle.load(f)
            logger.info("Loaded FAISS index with %d vectors", self._index.ntotal)
        else:
            self._index = faiss.IndexFlatIP(384)
            self._texts = []
            logger.info("Created new FAISS index")

    def _embed(self, text: str):
        import numpy as np
        self._load_encoder()
        vec = self._encoder.encode([text], normalize_embeddings=True)
        return vec.astype("float32")

    def _save(self):
        import faiss
        faiss.write_index(self._index, settings.faiss_index_path)
        with open(_META_PATH, "wb") as f:
            pickle.dump(self._texts, f)

    def check_and_store(self, text: str) -> tuple[bool, int, str]:
        """
        Returns (is_viral, count_of_similar, nearest_message_text).
        Always stores the new message in the index.
        """
        try:
            import faiss  # noqa: F401
        except ModuleNotFoundError:
            logger.warning("faiss not installed — skipping virality check")
            return False, 0, ""

        if self._index is None:
            self._load_index()

        vec = self._embed(text)

        is_viral = False
        count = 0
        nearest = ""

        if self._index.ntotal > 0:
            scores, indices = self._index.search(vec, k=min(10, self._index.ntotal))
            similar = [
                (scores[0][i], self._texts[indices[0][i]])
                for i in range(len(indices[0]))
                if scores[0][i] >= settings.virality_threshold
            ]
            count = len(similar)
            if count > 0:
                is_viral = True
                nearest = similar[0][1]

        import faiss as _faiss
        self._index.add(vec)
        self._texts.append(text)

        os.makedirs(Path(settings.faiss_index_path).parent, exist_ok=True)
        self._save()

        return is_viral, count, nearest


virality_tracker = ViralityTracker()
