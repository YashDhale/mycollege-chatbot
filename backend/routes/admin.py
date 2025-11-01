from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from backend.config import ADMIN_USER, ADMIN_PASS, JWT_SECRET
from jose import jwt
from datetime import datetime, timedelta
from backend.core.db import init_db
import os

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(payload: LoginRequest):
    if payload.username == ADMIN_USER and payload.password == ADMIN_PASS:
        to_encode = {"sub": payload.username, "exp": datetime.utcnow() + timedelta(hours=6)}
        token = jwt.encode(to_encode, JWT_SECRET, algorithm="HS256")
        return {"access_token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@router.post("/init")
def initialize():
    init_db()
    return {"status": "ok", "msg": "DB initialized"}
