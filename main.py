
from pathlib import Path

from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="EventBeep Job Feed API",
    description="API for searching fresher-friendly job listings.",
    version="1.0.0"
)

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
jobs = load(str(DATA_PATH))


@app.get("/")
def home():
    return {
        "message": "Welcome to EventBeep Job Feed API",
        "docs": "/docs"
    }


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "total": len(results),
        "jobs": results
    }
