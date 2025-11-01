import datetime
from sqlalchemy import (create_engine, MetaData, Table, Column, Integer, String,
                        DateTime, Text)
from sqlalchemy import insert, select
from sqlalchemy.orm import sessionmaker
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "analytics.db"
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False, future=True)
metadata = MetaData()

logs = Table(
    "logs",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("timestamp", DateTime, default=datetime.datetime.utcnow),
    Column("user_id", String(64), nullable=True),
    Column("query", Text, nullable=False),
    Column("response", Text, nullable=False),
    Column("latency_ms", Integer, nullable=True),
    Column("source", String(128), nullable=True)
)

def init_db():
    metadata.create_all(engine)

def log_interaction(query: str, response: str, latency_ms: int = None, user_id: str = None, source: str = None):
    with engine.begin() as conn:
        stmt = insert(logs).values(
            timestamp=datetime.datetime.utcnow(),
            user_id=user_id,
            query=query,
            response=response,
            latency_ms=latency_ms,
            source=source
        )
        conn.execute(stmt)

def get_summary(limit=1000):
    with engine.connect() as conn:
        stmt = select(logs).order_by(logs.c.timestamp.desc()).limit(limit)
        res = conn.execute(stmt)
        rows = [dict(r) for r in res.fetchall()]
    return rows
