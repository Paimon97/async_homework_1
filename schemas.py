from pydantic import BaseModel
from typing import List, Optional, Dict

class Response(BaseModel):
    job_id: Optional[str] = None
    status: str
    result: Optional[Dict] = None

class Ping(BaseModel):
    status: str 