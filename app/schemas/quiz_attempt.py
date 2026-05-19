from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict


class AttemptAnswer(BaseModel):
    question_id: str
    user_answer: Any


class QuizAttemptCreate(BaseModel):
    answers: list[AttemptAnswer]


class QuizAttemptResponse(BaseModel):
    id: str
    quiz_id: str
    score: int
    total: int
    results: list
    completed_at: datetime | None


class QuizAttemptSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    score: int
    total: int
    completed_at: datetime | None
