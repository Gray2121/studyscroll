from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.deck import Deck
from app.models.card import Card
from app.models.topic import Topic
from app.schemas.deck import DeckCreate

_PLACEHOLDER_CARDS = [
    {"title": "Introduction", "body": "Welcome to your study deck."},
    {"title": "Key Concept", "body": "This card covers the main concept."},
    {"title": "Summary", "body": "This card summarizes the key points."},
]


async def create_deck(
    session: AsyncSession, user_id: str, topic_id: str, data: DeckCreate
) -> Deck | None:
    result = await session.execute(
        select(Topic).where(Topic.id == topic_id, Topic.user_id == user_id)
    )
    if not result.scalar_one_or_none():
        return None

    generation_number = 1
    if data.parent_deck_id:
        parent_result = await session.execute(
            select(Deck).where(Deck.id == data.parent_deck_id)
        )
        parent = parent_result.scalar_one_or_none()
        if parent:
            generation_number = parent.generation_number + 1

    deck = Deck(
        topic_id=topic_id,
        user_id=user_id,
        parent_deck_id=data.parent_deck_id,
        focus_prompt=data.focus_prompt,
        generation_number=generation_number,
        status="ready",
        card_count=len(_PLACEHOLDER_CARDS),
    )
    session.add(deck)
    await session.flush()

    for i, content in enumerate(_PLACEHOLDER_CARDS):
        session.add(Card(deck_id=deck.id, position=i, card_type="text", content=content))

    await session.commit()
    await session.refresh(deck)
    return deck


async def get_deck(
    session: AsyncSession, user_id: str, deck_id: str
) -> tuple[Deck, str] | None:
    result = await session.execute(
        select(Deck)
        .where(Deck.id == deck_id, Deck.user_id == user_id)
        .options(selectinload(Deck.cards), selectinload(Deck.topic))
    )
    deck = result.scalar_one_or_none()
    if not deck:
        return None
    return deck, deck.topic.title


async def delete_deck(session: AsyncSession, user_id: str, deck_id: str) -> bool:
    result = await session.execute(
        select(Deck).where(Deck.id == deck_id, Deck.user_id == user_id)
    )
    deck = result.scalar_one_or_none()
    if not deck:
        return False
    await session.delete(deck)
    await session.commit()
    return True
