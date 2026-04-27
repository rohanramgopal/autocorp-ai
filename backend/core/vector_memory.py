import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from backend.config import DATA_DIR


class VectorMemory:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index_path = DATA_DIR / "vector.index"
        self.meta_path = DATA_DIR / "vector_meta.json"
        self.dim = 384

        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))
        else:
            self.index = faiss.IndexFlatL2(self.dim)

        if self.meta_path.exists():
            with open(self.meta_path, "r", encoding="utf-8") as file:
                self.metadata = json.load(file)
        else:
            self.metadata = []

    def _save(self):
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, "w", encoding="utf-8") as file:
            json.dump(self.metadata, file, indent=4)

    def add(self, text: str, meta: dict):
        embedding = self.model.encode([text])
        vector = np.array(embedding).astype("float32")

        self.index.add(vector)
        self.metadata.append({
            "text": text,
            "meta": meta
        })
        self._save()

    def search(self, query: str, top_k: int = 5):
        if self.index.ntotal == 0:
            return []

        embedding = self.model.encode([query])
        vector = np.array(embedding).astype("float32")

        distances, indices = self.index.search(vector, top_k)

        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.metadata):
                item = self.metadata[idx]
                results.append({
                    "text": item["text"],
                    "meta": item["meta"],
                    "distance": float(distance)
                })

        return results
