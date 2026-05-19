from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import select

import app.models  # registers all models with SQLAlchemy metadata
from app.core.database import engine, Base, async_session
from app.models.user import User
from app.routers import topics, decks, quizzes, interactions, jobs


@asynccontextmanager
async def lifespan(application: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        result = await session.execute(select(User).where(User.id == "test-user-id"))
        if not result.scalar_one_or_none():
            session.add(User(
                id="test-user-id",
                email="test@test.com",
                hashed_password="not-a-real-hash",
                display_name="Test User",
            ))
            await session.commit()

    yield


app = FastAPI(title="studyscroll", lifespan=lifespan)

app.include_router(topics.router, prefix="/api/v1")
app.include_router(decks.router, prefix="/api/v1")
app.include_router(quizzes.router, prefix="/api/v1")
app.include_router(interactions.router, prefix="/api/v1")
app.include_router(jobs.router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}
