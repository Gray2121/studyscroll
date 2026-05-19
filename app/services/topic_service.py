from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.topic import Topic
from app.models.deck import Deck
from app.models.card import Card
from app.schemas.topic import TopicCreate

_PLACEHOLDER_CARDS = [
    {"title": "Introduction", "body": "Welcome to your study deck. This card introduces the topic."},
    {"title": "Key Concept", "body": "This card covers the main concept of the topic."},
    {"title": "Summary", "body": "This card summarizes the key points covered in the deck."},
]


async def create_topic(session: AsyncSession, user_id: str, data: TopicCreate) -> tuple[Topic, int]:
    topic = Topic(
        user_id=user_id,
        title=data.title,
        prompt_text=data.prompt_text,
        status="ready",
    )
    session.add(topic)
    await session.flush()

    deck = Deck(
        topic_id=topic.id,
        user_id=user_id,
        status="ready",
        generation_number=1,
        card_count=len(_PLACEHOLDER_CARDS),
    )
    session.add(deck)
    await session.flush()

    for i, content in enumerate(_PLACEHOLDER_CARDS):
        session.add(Card(deck_id=deck.id, position=i, card_type="text", content=content))

    await session.commit()
    await session.refresh(topic)
    return topic, 1


async def list_topics(
    session: AsyncSession, user_id: str, limit: int, offset: int
) -> list[dict]:
    result = await session.execute(
        select(Topic, func.count(Deck.id).label("deck_count"))
        .outerjoin(Deck, Deck.topic_id == Topic.id)
        .where(Topic.user_id == user_id)
        .group_by(Topic.id)
        .order_by(Topic.created_at.desc())
        .limit(limit)
        .offset(offset)
    )
    return [{"topic": row.Topic, "deck_count": row.deck_count} for row in result.all()]


async def get_topic(session: AsyncSession, user_id: str, topic_id: str) -> Topic | None:
    result = await session.execute(
        select(Topic)
        .where(Topic.id == topic_id, Topic.user_id == user_id)
        .options(selectinload(Topic.decks))
    )
    return result.scalar_one_or_none()


async def delete_topic(session: AsyncSession, user_id: str, topic_id: str) -> bool:
    result = await session.execute(
        select(Topic).where(Topic.id == topic_id, Topic.user_id == user_id)
    )
    topic = result.scalar_one_or_none()
    if not topic:
        return False
    await session.delete(topic)
    await session.commit()
    return True
