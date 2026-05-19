from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.quiz import QuizResponse, QuizDetailResponse
from app.schemas.quiz_question import QuizQuestionResponse
from app.schemas.quiz_attempt import QuizAttemptCreate, QuizAttemptResponse, QuizAttemptSummary
from app.services import quiz_service

TEST_USER_ID = "test-user-id"

router = APIRouter(tags=["quizzes"])


@router.post(
    "/decks/{deck_id}/quizzes",
    response_model=QuizResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_quiz(deck_id: str, session: AsyncSession = Depends(get_db)):
    quiz = await quiz_service.create_quiz(session, TEST_USER_ID, deck_id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Deck not found")
    return QuizResponse.model_validate(quiz)


@router.get("/quizzes/{quiz_id}", response_model=QuizDetailResponse)
async def get_quiz(quiz_id: str, session: AsyncSession = Depends(get_db)):
    quiz = await quiz_service.get_quiz(session, TEST_USER_ID, quiz_id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return QuizDetailResponse(
        id=quiz.id,
        deck_id=quiz.deck_id,
        question_count=quiz.question_count,
        status=quiz.status,
        created_at=quiz.created_at,
        questions=[QuizQuestionResponse.model_validate(q) for q in quiz.questions],
    )


@router.post(
    "/quizzes/{quiz_id}/attempts",
    response_model=QuizAttemptResponse,
    status_code=status.HTTP_201_CREATED,
)
async def submit_attempt(
    quiz_id: str, data: QuizAttemptCreate, session: AsyncSession = Depends(get_db)
):
    attempt = await quiz_service.submit_attempt(session, TEST_USER_ID, quiz_id, data)
    if not attempt:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return QuizAttemptResponse(
        id=attempt.id,
        quiz_id=attempt.quiz_id,
        score=attempt.score,
        total=attempt.total,
        results=attempt.answers,
        completed_at=attempt.completed_at,
    )


@router.get("/quizzes/{quiz_id}/attempts", response_model=list[QuizAttemptSummary])
async def list_attempts(quiz_id: str, session: AsyncSession = Depends(get_db)):
    attempts = await quiz_service.list_attempts(session, TEST_USER_ID, quiz_id)
    if attempts is None:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return [QuizAttemptSummary.model_validate(a) for a in attempts]
