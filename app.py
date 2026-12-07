"""FastAPI wrapper for the job-feed search."""
from pathlib import Path
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed Search", version="1.0.0")
DATA_PATH = Path(__file__).parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None),
    q: str | None = Query(default=None, description="Substring to match in job title"),
    fresher_only: bool = Query(default=True),
):
    jobs = load(str(DATA_PATH))
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
