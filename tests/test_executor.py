from datetime import datetime, timedelta
from job_scheduler.models import Job, JobStatus
from job_scheduler.executor import execute_job

def test_one_time_job_completes():
    job = Job(
        id=1,
        status=JobStatus.scheduled,
        run_at=datetime.utcnow(),
        payload={}
    )

    execute_job(job)

    assert job.status == JobStatus.completed

def test_recurring_job_reschedules():
    job = Job(
        id=2,
        status=JobStatus.scheduled,
        run_at=datetime.utcnow(),
        interval=10,
        payload={}
    )

    execute_job(job)

    assert job.status == JobStatus.scheduled
    assert job.run_at > datetime.utcnow()
