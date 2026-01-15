import time
from datetime import datetime
from job_scheduler.store import all_jobs
from job_scheduler.executor import execute_job
from job_scheduler.models import JobStatus

def scheduler_loop() :
    while True :
        now = datetime.utcnow()
        for job in all_jobs():
            if job.status == JobStatus.scheduled and job.run_at <= now :
                execute_job(job)
        time.sleep(1)
        