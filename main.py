from fastapi import FastAPI
from job_scheduler.api import router
from job_scheduler.scheduler import scheduler_loop
import threading 

app = FastAPI()
app.include_router(router)

@app.on_event("startup")
def start_scheduler():
    threading.Thread(target=scheduler_loop, daemon=True).start()

