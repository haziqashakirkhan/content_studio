import logging
import os
import threading
import uuid
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

load_dotenv()
app = FastAPI(title="Content Studio")
jobs: dict[str, dict] = {}
busy = threading.Lock()
INDEX = Path(__file__).parent.parent / "static" / "index.html"


class Request(BaseModel):
    topic: str = Field(min_length=3, max_length=200)


def work(job_id, topic):
    job = jobs[job_id]
    try:
        from app import pipeline

        def on_stage(_):
            job["done"] += 1

        job["report"] = pipeline.run(topic, on_stage)
        job["status"] = "complete"
    except Exception:
        logger.exception("Generation failed")
        job["status"] = "failed"
    finally:
        busy.release()


@app.get("/")
def home():
    return FileResponse(INDEX)


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/api/jobs", status_code=202)
def create(req: Request):
    if not os.getenv("GROQ_API_KEY"):
        raise HTTPException(503, "Add GROQ_API_KEY, then restart.")
    if not busy.acquire(blocking=False):
        raise HTTPException(429, "Another report is being written. Try again shortly.")
    job_id = uuid.uuid4().hex
    jobs[job_id] = {"status": "running", "done": 0, "report": ""}
    threading.Thread(target=work, args=(job_id, req.topic), daemon=True).start()
    return {"id": job_id}


@app.get("/api/jobs/{job_id}")
def status(job_id: str):
    if job_id not in jobs:
        raise HTTPException(404, "Report not found. The server may have restarted.")
    return jobs[job_id]
