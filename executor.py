from datetime import datetime, timedelta
from job_scheduler.models import Job, JobStatus

def execute_job(job : Job) :
    try :
        job.status = JobStatus.running
        print(f"Excuting job {job.id}")
        job.status = JobStatus.completed

        if job.interval :
            job.run_at = datetime.utcnow() + timedelta(seconds=job.interval)
            job.status = JobStatus.scheduled

        
    except Exception as e :
        job.retries -= 1
        job.last_error = str(e)
        job.status = JobStatus.failed if job.retries <= 0 else JobStatus.scheduled