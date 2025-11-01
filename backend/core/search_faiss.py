import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# ---------- CONFIG ----------
index_file = 'backend/data/faiss_index.bin'
metadata_file = 'backend/data/faiss_metadata.jsonl'
model_name = 'all-MiniLM-L6-v2'
# ----------------------------

# Load model
model = SentenceTransformer(model_name)

# Load FAISS index
index = faiss.read_index(index_file)

# Load metadata
metadata = []
with open(metadata_file, 'r', encoding='utf-8') as f:
    for line in f:
        metadata.append(json.loads(line))

print(f"Loaded FAISS index with {index.ntotal} vectors and {len(metadata)} metadata records.")

# ---------- SEARCH FUNCTION ----------
def search(query, k=5):
    # Encode query
    q_emb = model.encode([query]).astype('float32')

    # Search FAISS
    D, I = index.search(q_emb, k)

    # Collect results
    results = []
    for idx, dist in zip(I[0], D[0]):
        record = metadata[idx]
        results.append({
            "college": record["college"],
            "chunk_index": record["chunk_index"],
            "text": record["text"][:300] + "...",  # show first 300 chars
            "distance": float(dist)
        })
    return results

# ---------- INTERACTIVE LOOP ----------
if __name__ == "__main__":
    while True:
        query = input("\nEnter your query (or 'exit'): ")
        if query.lower() == "exit":
            break

        results = search(query, k=5)
        print("\nTop results:\n")
        for i, r in enumerate(results, 1):
            print(f"{i}. College: {r['college']} | Chunk: {r['chunk_index']} | Distance: {r['distance']:.4f}")
            print(f"   Text: {r['text']}\n")

