from fastapi import APIRouter, HTTPException
from job_scheduler.models import Job
from job_scheduler.store import add_job, get_job, delete_job, jobs

router = APIRouter()

@router.post("/jobs")
def create_job(job : Job) :
    if job.id in jobs :
        raise HTTPException(status_code = 400, detail = "Job already exists")
    add_job(job)
    return job


@router.get("/jobs/{job_id}")
def fetch_job(job_id : int) :
    job = get_job(job_id)
    if not job :
        raise HTTPException(status_code = 404, detail = "Job not found")
    return job

@router.delete("/jobs/{job_id}")
def delete_job(job_id : int) :
    job = get_job(job_id)
    if not job :
        raise HTTPException(status_code = 404, detail = "Job not found")
    delete_job(job_id)
    return { "message" : "deleted"}

@router.get("/")
def health_check():
    return {"status": "ok"}