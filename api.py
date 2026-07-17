from fastapi import APIRouter, BackgroundTasks
import asyncio


from legacy_client import get_user_todos_sync
from schemas import Response
from storage import storage
from service import start_report_generation

router = APIRouter()

@router.post('/reports/{user_id}', response_model=Response)
async def start_user_report(user_id : int):
    job_id = await start_report_generation(user_id)
    return Response(
        job_id = job_id,
        status = "running"
    )

@router.get('/reports/jobs/{job_id}', response_model=Response)
async def get_job_status(job_id : str):
    job_data = storage.get_job(job_id)

    response = Response(
        job_id=job_data["job_id"],
        status=job_data["status"],
        result=job_data.get("result")
    )
    return response

@router.get("/ping", response_model=Response)
async def ping():
    return Response(status="ok")