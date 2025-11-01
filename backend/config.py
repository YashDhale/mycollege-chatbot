import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).parent
load_dotenv(ROOT.parent / ".env")

API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
DATA_DIR = Path(os.getenv("DATA_DIR", ROOT / "data"))
FAISS_INDEX_PATH = DATA_DIR / os.getenv("FAISS_INDEX", "all_colleges_faiss.index")
EMBEDDINGS_JSONL = DATA_DIR / os.getenv("EMBEDDINGS_JSONL", "all_colleges_embeddings.jsonl")
METADATA_JSONL = DATA_DIR / os.getenv("METADATA_JSONL", "faiss_metadata.jsonl")

JWT_SECRET = os.getenv("JWT_SECRET", "change-this-secret")
ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASS = os.getenv("ADMIN_PASS", "password")  # change in production
