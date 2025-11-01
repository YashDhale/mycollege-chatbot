from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import chat, analytics, admin
from backend.core.db import init_db
from backend.config import API_HOST, API_PORT
import uvicorn


# Create FastAPI app
app = FastAPI(title="MyCollege Chatbot Backend")

# --- CORS Middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
        "http://localhost:5173",   # optional (Vite)
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Register Routers ---
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])


# --- Startup event ---
@app.on_event("startup")
def on_startup():
    init_db()
    print("\n✅ Database initialized successfully!")


# --- Show routes for debugging ---
@app.on_event("startup")
async def show_routes():
    print("\n=== Registered Routes ===")
    for route in app.routes:
        print(f"{route.path}  -->  {route.name}")
    print("==========================\n")


# --- Root route ---
@app.get("/")
def root():
    return {"message": "MyCollege Chatbot backend running"}


# --- Run server ---
if __name__ == "__main__":
    uvicorn.run("app:app", host=API_HOST, port=API_PORT, reload=True)
