import asyncio
import httpx
from typing import Dict, Any

from legacy_client import get_user_todos_sync
from storage import storage

async def get_user_data(user_id: int) -> Dict[str, Any]:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://dummyjson.com/users/{user_id}")
        response.raise_for_status()
        return response.json()
    
async def get_todos_from_legacy(user_id: int) -> Dict[str, Any]:
    loop = asyncio.get_running_loop()
    result = await loop.run_in_executor(None, get_user_todos_sync, user_id)
    return result

async def create_report(job_id: str, user_id: int) -> None:
    user_data, todos_data = await asyncio.gather(
        get_user_data(user_id),
        get_todos_from_legacy(user_id),
    )

    todos_items = todos_data.get("todos", [])
    total_todos = len(todos_items)
    completed_todos = sum(1 for todo in todos_items if todo.get("completed", False))
        
    report_result = {
        "user": {
            "user_id": user_data.get("id"),
            "user_name": f"{user_data.get('firstName', '')} {user_data.get('lastName', '')}".strip(),
            "email": user_data.get("email")
        },
        "todos": {
            "total": total_todos,
            "completed": completed_todos,
            "items": todos_items
        }
    }
        
    storage.update_job_status(job_id, "done", report_result)    


async def start_report_generation(user_id: int) -> str:
    import uuid
    
    job_id = str(uuid.uuid4())
    storage.create_job(job_id, user_id)
    asyncio.create_task(create_report(job_id, user_id))
    
    return job_id