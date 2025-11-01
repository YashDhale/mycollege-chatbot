from sentence_transformers import SentenceTransformer
import numpy as np

# Load the same model used to build FAISS
_model_name = "all-MiniLM-L6-v2"
_model = SentenceTransformer(_model_name)

def load_embedding_for_text_fallback(text: str):
    """
    Generates a real embedding for the input text using SentenceTransformer.
    """
    emb = _model.encode([text])
    return np.array(emb, dtype="float32")[0]


# --- Debug check ---
if __name__ == "__main__":
    vec = load_embedding_for_text_fallback("test query for college")
    print("✅ Embedding shape:", vec.shape)
    print("🧠 First 5 numbers:", vec[:5])
