from datetime import datetime
from job_scheduler.models import Job, JobStatus

def test_job_creation() :
    job = Job(
        id= 1,
        status = JobStatus.scheduled,
        run_at = datetime.utcnow(),
        payload = {"task" : "email"}
    )

    assert job.id == 1
    assert job.status == JobStatus.scheduled
    assert job.retries == 0
    assert job.last_error is None
