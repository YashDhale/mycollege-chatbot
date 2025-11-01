import json
import numpy as np
import faiss
from pathlib import Path
from typing import List, Dict, Any
from backend.config import FAISS_INDEX_PATH, EMBEDDINGS_JSONL, METADATA_JSONL

class FaissEngine:
    def __init__(self, index_path: Path = FAISS_INDEX_PATH):
        self.index_path = index_path
        self.index = None
        self.metadata = []
        self._load_index_and_metadata()

    def _load_index_and_metadata(self):
        # load index if provided, otherwise try to rebuild from embeddings jsonl
        if self.index_path.exists():
            print(f"Loading FAISS index from {self.index_path}")
            self.index = faiss.read_index(str(self.index_path))
        else:
            # Attempt to build index from embeddings file if present
            if EMBEDDINGS_JSONL.exists():
                print("FAISS index file not found. Rebuilding from embeddings JSONL...")
                embeddings = []
                meta = []
                with open(EMBEDDINGS_JSONL, "r", encoding="utf-8") as f:
                    for line in f:
                        obj = json.loads(line)
                        embeddings.append(obj["embedding"])
                        meta.append(obj.get("meta", {}))
                arr = np.array(embeddings).astype("float32")
                d = arr.shape[1]
                index = faiss.IndexFlatIP(d)  # inner product (cosine if embeddings normalized)
                index.add(arr)
                self.index = index
                # optionally save
                faiss.write_index(self.index, str(self.index_path))
                self.metadata = meta
                # save metadata file
                with open(METADATA_JSONL, "w", encoding="utf-8") as m:
                    for item in meta:
                        m.write(json.dumps(item) + "\n")
            else:
                raise RuntimeError("No FAISS index or embeddings file found in data directory.")

        # load metadata if exists
        if METADATA_JSONL.exists():
            with open(METADATA_JSONL, "r", encoding="utf-8") as f:
                self.metadata = [json.loads(line) for line in f]

    def search(self, query_embedding: List[float], top_k: int = 5):
        import numpy as np
        emb = np.array([query_embedding]).astype("float32")
        # if index needs normalized vectors for cosine similarity, ensure normalization done upstream
        D, I = self.index.search(emb, top_k)
        results = []
        for score, idx in zip(D[0], I[0]):
            meta = self.metadata[idx] if idx < len(self.metadata) else {}
            results.append({"score": float(score), "index": int(idx), "meta": meta})
        return results
