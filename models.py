from enum import Enum
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class JobStatus(str,Enum) :
    scheduled = "scheduled"
    running = "running"
    failed = "failed"
    completed = "completed"
    paused = "paused"
 
class Job(BaseModel):
    id : int
    status : JobStatus
    run_at : datetime
    interval : Optional[int] = None 
    retries : int = 0
    payload : Dict[str, Any]
    last_error : Optional[str] = None 