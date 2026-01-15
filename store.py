from typing import Dict
from job_scheduler.models import Job

jobs : dict[int, Job] = {}

def add_job(job : Job) :
    jobs[job.id] = job

def get_job(job_id : int) -> Job | None :
    return jobs.get(job_id)

def delete_job(job_id : int) :
    jobs.pop(job_id, None)

def all_jobs():
    return jobs.values()
