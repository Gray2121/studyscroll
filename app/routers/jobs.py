from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.generation_job import GenerationJob
from app.schemas.generation_job import GenerationJobResponse

TEST_USER_ID = "test-user-id"

router = APIRouter(tags=["jobs"])


@router.get("/jobs/{job_id}", response_model=GenerationJobResponse)
async def get_job(job_id: str, session: AsyncSession = Depends(get_db)):
    result = await session.execute(
        select(GenerationJob).where(
            GenerationJob.id == job_id,
            GenerationJob.user_id == TEST_USER_ID,
        )
    )
    job = result.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return GenerationJobResponse.model_validate(job)
