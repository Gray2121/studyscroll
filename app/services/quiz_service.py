from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.quiz import Quiz
from app.models.quiz_question import QuizQuestion
from app.models.quiz_attempt import QuizAttempt
from app.models.deck import Deck
from app.schemas.quiz_attempt import QuizAttemptCreate

_PLACEHOLDER_QUESTIONS = [
    {
        "question": "What is the primary benefit of studying with flashcards?",
        "options": ["Active recall", "Passive reading", "Note-taking", "Highlighting"],
        "correct_answer": "Active recall",
        "explanation": "Active recall forces your brain to retrieve information, strengthening memory.",
    },
    {
        "question": "How many spaced repetitions are recommended for solid retention?",
        "options": ["3-5", "1-2", "10-20", "Just once"],
        "correct_answer": "3-5",
        "explanation": "Research supports 3-5 spaced repetitions for long-term memory consolidation.",
    },
    {
        "question": "Which technique involves reviewing material at increasing time intervals?",
        "options": ["Spaced repetition", "Cramming", "Highlighting", "Re-reading"],
        "correct_answer": "Spaced repetition",
        "explanation": "Spaced repetition exploits the spacing effect to maximize retention efficiency.",
    },
]


async def create_quiz(session: AsyncSession, user_id: str, deck_id: str) -> Quiz | None:
    result = await session.execute(
        select(Deck).where(Deck.id == deck_id, Deck.user_id == user_id)
    )
    if not result.scalar_one_or_none():
        return None

    quiz = Quiz(
        deck_id=deck_id,
        user_id=user_id,
        question_count=len(_PLACEHOLDER_QUESTIONS),
        status="ready",
    )
    session.add(quiz)
    await session.flush()

    for i, q in enumerate(_PLACEHOLDER_QUESTIONS):
        session.add(QuizQuestion(quiz_id=quiz.id, position=i, question_type="mcq", content=q))

    await session.commit()
    await session.refresh(quiz)
    return quiz


async def get_quiz(session: AsyncSession, user_id: str, quiz_id: str) -> Quiz | None:
    result = await session.execute(
        select(Quiz)
        .where(Quiz.id == quiz_id, Quiz.user_id == user_id)
        .options(selectinload(Quiz.questions))
    )
    return result.scalar_one_or_none()


async def submit_attempt(
    session: AsyncSession, user_id: str, quiz_id: str, data: QuizAttemptCreate
) -> QuizAttempt | None:
    result = await session.execute(
        select(Quiz)
        .where(Quiz.id == quiz_id, Quiz.user_id == user_id)
        .options(selectinload(Quiz.questions))
    )
    quiz = result.scalar_one_or_none()
    if not quiz:
        return None

    question_map = {q.id: q for q in quiz.questions}
    results = []
    score = 0

    for answer in data.answers:
        question = question_map.get(answer.question_id)
        if not question:
            continue
        correct = question.content.get("correct_answer")
        is_correct = str(answer.user_answer) == str(correct)
        if is_correct:
            score += 1
        results.append({
            "question_id": answer.question_id,
            "user_answer": answer.user_answer,
            "correct_answer": correct,
            "is_correct": is_correct,
            "explanation": question.content.get("explanation", ""),
        })

    now = datetime.now(timezone.utc)
    attempt = QuizAttempt(
        quiz_id=quiz_id,
        user_id=user_id,
        score=score,
        total=len(results),
        answers=results,
        started_at=now,
        completed_at=now,
    )
    session.add(attempt)
    await session.commit()
    await session.refresh(attempt)
    return attempt


async def list_attempts(
    session: AsyncSession, user_id: str, quiz_id: str
) -> list[QuizAttempt] | None:
    result = await session.execute(
        select(Quiz).where(Quiz.id == quiz_id, Quiz.user_id == user_id)
    )
    if not result.scalar_one_or_none():
        return None

    result = await session.execute(
        select(QuizAttempt)
        .where(QuizAttempt.quiz_id == quiz_id, QuizAttempt.user_id == user_id)
        .order_by(QuizAttempt.completed_at.desc())
    )
    return list(result.scalars().all())
