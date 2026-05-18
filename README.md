# [Know-your-college](https://github.com/Nish909chay/Know-your-college)

> An intelligent, domain-specific AI chatbot for college information — powered by a fully local RAG pipeline.

---

## 🎓 What is Know-Your-College?

**Know-Your-College** is a smart college information chatbot built for students, faculty, and visitors. Instead of hunting through PDFs, outdated web pages, and buried links, users can ask natural language questions and get instant, accurate, document-grounded answers.

The system is built on a **hybrid Retrieval-Augmented Generation (RAG)** architecture that combines FAISS-based semantic search with a locally hosted LLM — meaning the entire pipeline runs offline, with no external API dependencies and complete data privacy.

---

## ✨ Key Features

- 💬 **Natural language Q&A** — Ask anything about admissions, fees, placements, facilities, departments
- 🔍 **Semantic search** — FAISS vector index over embedded college documents
- 🤖 **Local LLM responses** — Grounded, context-aware answers via Ollama (LLaMA/Mistral)
- 🔄 **Multi-turn conversations** — Follow-up questions with full context retention
- 🛡️ **Admin dashboard** — Secure document upload, CRUD, real-time analytics
- 📊 **Analytics** — Query logs, trending topics, response latency, usage patterns
- 🔒 **Fully offline** — No external APIs; all inference on local infrastructure

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python) |
| Frontend | React + TypeScript (Vite) |
| Vector Search | FAISS |
| Embeddings | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| LLM | Ollama (LLaMA / Mistral — local) |
| Database | SQLite / PostgreSQL |
| Auth | JWT-based session management |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- [Ollama](https://ollama.ai) installed and running locally

### Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Pull a local LLM via Ollama

```bash
ollama pull llama3
# or
ollama pull mistral
```

### Ingest college documents

Place PDFs/text files in `backend/data/documents/` and run:

```bash
python backend/scripts/ingest.py
```

---

## 📁 Project Structure

```
know-your-college/
├── backend/
│   ├── app.py                  # FastAPI entrypoint
│   ├── routes/                 # chat, admin, analytics, auth, sessions
│   ├── core/
│   │   ├── db.py               # SQLAlchemy database layer
│   │   ├── embedder.py         # Embedding generation
│   │   └── retriever.py        # FAISS search logic
│   ├── data/
│   │   ├── faiss_index.bin     # Vector index
│   │   └── faiss_metadata.jsonl
│   └── scripts/
│       └── ingest.py           # Document ingestion pipeline
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Chat.tsx
│   │   │   └── AdminPanel.tsx
│   │   └── App.tsx
│   └── package.json
└── README.md
```

---

## 👥 Team

| Name | Roll No |
|---|---|
| Yash Dhale | 642403021 |
| Omkar Kumbhar | 642403011 |
| Om Munde | 642403012 |
| Nishchay Bhosale | 642403015 |

**Guide:** Dr. Tanuja R. Pattanshetti
**Institution:** COEP Technological University, Pune — Dept. of Computer Science & Engineering

---

## 📄 License

This project is for academic purposes under COEP Technological University.
