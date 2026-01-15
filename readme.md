# Job Scheduler (Python + FastAPI)

A modular, extensible job scheduling system built in Python using **FastAPI**.  
This project incrementally evolves from an in-memory scheduler to a production-grade system with retries, persistence, workers, metrics, and optional leader election.

The goal of this project is to demonstrate **backend and distributed systems fundamentals**, not just CRUD APIs.

---

## 🚀 Features (Current)

- ⏰ Time-based job scheduling  
- 🔁 Recurring jobs (interval-based)  
- 🧠 In-memory job store  
- 🔄 Retry tracking  
- 📡 REST API for job management  
- 🧪 Pytest-based test suite  
- 🧩 Clean, layered architecture  

---

## 🧭 Roadmap

This project is built step by step following a realistic backend evolution path:

- In-memory scheduler ✅  
- Recurring jobs ✅  
- Persistence (SQLite / Postgres) ⏳  
- Retry backoff (exponential) ⏳  
- Worker pool (thread / async) ⏳  
- Metrics & observability ⏳  
- Leader election (optional, distributed) ⏳  

---

## 🏗️ Architecture
job-scheduler/

├── main.py # FastAPI app & startup

├── api.py # HTTP routes

├── models.py # Job & JobStatus models

├── store.py # Job storage abstraction

├── scheduler.py # Scheduling loop

├── executor.py # Job execution logic

├── tests/ # Pytest test suite



### Design Principles

- Separation of concerns  
- Scheduler logic ≠ execution logic  
- Storage abstracted for easy DB migration  
- Testable core logic (no tight coupling)  

---

## 📦 Job Model

Each job includes:

- `id`: unique identifier  
- `status`: `scheduled` / `running` / `failed` / `completed` / `paused`  
- `run_at`: execution timestamp (UTC)  
- `interval`: optional recurring interval (seconds)  
- `retries`: remaining retry attempts  
- `payload`: arbitrary JSON payload  
- `last_error`: failure reason (if any)  

---

## 🌐 API Endpoints

### Create Job
**POST** `/jobs`

Example request body:

```json
{
  "id": 1,
  "status": "scheduled",
  "run_at": "2026-01-15T18:00:00Z",
  "interval": 60,
  "payload": {
    "task": "send_email"
  }
}

Get Job

GET /jobs/{job_id}

Delete Job

DELETE /jobs/{job_id}

API Docs

Swagger UI available at:
http://127.0.0.1:8000/docs


## 🧪 Testing

This project uses **pytest** with isolated tests per layer.

### Run tests
```bash
pytest -v


Covered Areas

Model validation

In-memory store behavior

Job execution logic

FastAPI endpoints

▶️ Running Locally
1. Install dependencies
pip install fastapi uvicorn pytest httpx

2. Start the server
uvicorn main:app --reload

3. Access API

API: http://127.0.0.1:8000

Docs: http://127.0.0.1:8000/docs