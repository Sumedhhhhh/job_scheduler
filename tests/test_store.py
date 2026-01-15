from datetime import datetime
from job_scheduler.models import Job, JobStatus
from job_scheduler.store import add_job, get_job, delete_job, jobs

def setup_function():
    jobs.clear()  # isolate tests

def test_add_and_get_job():
    job = Job(
        id=1,
        status=JobStatus.scheduled,
        run_at=datetime.utcnow(),
        payload={}
    )

    add_job(job)
    fetched = get_job(1)

    assert fetched is not None
    assert fetched.id == 1

def test_delete_job():
    job = Job(
        id=2,
        status=JobStatus.scheduled,
        run_at=datetime.utcnow(),
        payload={}
    )

    add_job(job)
    delete_job(2)

    assert get_job(2) is None
