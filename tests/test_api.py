from fastapi.testclient import TestClient
from job_scheduler.main import app
from job_scheduler.store import jobs
from datetime import datetime

client = TestClient(app)

def setup_function():
    jobs.clear()

def test_create_job():
    response = client.post(
        "/jobs",
        json={
            "id": 1,
            "status": "scheduled",
            "run_at": datetime.utcnow().isoformat(),
            "payload": {"task": "email"}
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

def test_get_missing_job():
    response = client.get("/jobs/999")
    assert response.status_code == 404
