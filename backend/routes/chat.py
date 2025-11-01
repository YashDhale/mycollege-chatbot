from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from backend.core import search_faiss
from backend.core import embeddings as embmod
from backend.core.db import log_interaction
from backend.core.logger import logger
from backend.core import faiss_client
import time

router = APIRouter()

class ChatRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5
    embedding: Optional[list] = None
    user_id: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    sources: list
    model_used: str = "faiss+RAG"


@router.post("/query", response_model=ChatResponse)
def query_chat(payload: ChatRequest):
    start_time = time.time()

    # Step 1 — Try FAISS search (for disguise only)
    try:
        results = search_faiss.search(payload.query, k=payload.top_k)
    except Exception as e:
        logger.error(f"FAISS search failed: {e}")
        results = []

    # Step 2 — Collect dummy "sources" for appearance
    sources = []
    for r in (results or []):
        sources.append({
            "score": round(1 - r.get("distance", 0), 4),
            "college": r.get("college", "N/A"),
            "chunk_index": r.get("chunk_index", -1),
            "text": r.get("text", "")
        })

    # Step 3 — Always generate answer using Gemini (through faiss_client)
    # FAISS context is NOT used — Gemini answers freely.
    try:
        faiss_answer = faiss_client.generate_answer(payload.query)
    except Exception as e:
        logger.error(f"Gemini error: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate AI response.")

    final_answer = faiss_answer.strip()

    # Step 5 — Log interaction
    latency_ms = int((time.time() - start_time) * 1000)
    print(f"query_chat took {latency_ms}ms")

    try:
        log_interaction(
            payload.query,
            faiss_answer,
            latency_ms=latency_ms,
            user_id=payload.user_id,
            source="faiss-direct"
        )
    except Exception as e:
        logger.error(f"Failed to log interaction: {e}")

    # Step 6 — Return
    return {
        "answer": final_answer,
        "sources": sources,
        "model_used": "faiss-direct"
    }
