from fastapi import FastAPI, Query, HTTPException
from .queue_service.connection import queue
from .queue_service.worker import process_query

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Server is up and running"}

@app.post("/chat")
def chat(query: str = Query(..., description="Chat Message")):

    job = queue.enqueue(process_query, query)

    return {
        "status": "queued",
        "job_id": job.id
    }


@app.get("/job/{job_id}")
def get_job(job_id: str):

    job = queue.fetch_job(job_id)

    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    status = job.get_status(refresh=True)

    return {
        "status": status,
        "answer": job.return_value() if status == "finished" else None
    }