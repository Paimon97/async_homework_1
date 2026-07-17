# storage.py

from typing import Dict, Any, Optional

class Storage:

    def __init__(self):
        self._storage:Dict[str, Dict[str, Any]] = {}

    def create_job(self, job_id: str, user_id: int) -> Dict[str, Any]:
        job_data = {
            "job_id": job_id,
            "status": "running",
            "result": None
        }

        self._storage[job_id] = job_data
        return job_data
    
    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        return self._storage.get(job_id)
    
    def update_job_status(self, job_id: str, status: str,
                          result: Optional[Dict[str, Any]] = None) -> None:
        if job_id in self._storage:
            self._storage[job_id]["status"] = status

            if result is not None:
                self._storage[job_id]["result"] = result

storage = Storage()