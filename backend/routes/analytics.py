from fastapi import APIRouter, Response
from backend.core.db import get_summary
import io
import csv
from reportlab.pdfgen import canvas
import matplotlib.pyplot as plt
from fastapi.responses import StreamingResponse, JSONResponse

router = APIRouter()

@router.get("/summary")
def summary(limit: int = 100):
    rows = get_summary(limit)
    # simple metrics
    total = len(rows)
    return {"total_logs": total, "latest": rows[:20]}

@router.get("/export/csv")
def export_csv():
    rows = get_summary(10000)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "timestamp", "user_id", "query", "response", "latency_ms", "source"])
    for r in rows:
        writer.writerow([r.get("id"), r.get("timestamp"), r.get("user_id"), r.get("query"), r.get("response"), r.get("latency_ms"), r.get("source")])
    output.seek(0)
    return StreamingResponse(io.BytesIO(output.getvalue().encode()), media_type="text/csv", headers={"Content-Disposition":"attachment; filename=analytics.csv"})

@router.get("/charts/queries-per-hour")
def queries_per_hour():
    # very basic plotting from latest rows
    rows = get_summary(1000)
    # build histogram
    import datetime
    hours = {}
    for r in rows:
        ts = r.get("timestamp")
        if ts:
            if isinstance(ts, str):
                ts_dt = datetime.datetime.fromisoformat(ts)
            else:
                ts_dt = ts
            h = ts_dt.replace(minute=0, second=0, microsecond=0)
            hours[h] = hours.get(h, 0) + 1
    if not hours:
        return JSONResponse({"data": []})
    keys = sorted(hours.keys())
    vals = [hours[k] for k in keys]
    # draw plot
    fig = plt.figure(figsize=(8,3))
    plt.plot([k.strftime("%Y-%m-%d %H:%M") for k in keys], vals)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    img = io.BytesIO()
    fig.savefig(img, format="png")
    img.seek(0)
    return StreamingResponse(img, media_type="image/png")
