from datetime import datetime
from pydantic import BaseModel, ConfigDict

from app.schemas.quiz_question import QuizQuestionResponse


class QuizResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    deck_id: str
    question_count: int
    status: str
    created_at: datetime


class QuizDetailResponse(QuizResponse):
    questions: list[QuizQuestionResponse]
