from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.deck import DeckCreate, DeckResponse, DeckDetailResponse
from app.schemas.card import CardResponse
from app.services import deck_service

TEST_USER_ID = "test-user-id"

router = APIRouter(tags=["decks"])


@router.post(
    "/topics/{topic_id}/decks",
    response_model=DeckResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_deck(
    topic_id: str, data: DeckCreate, session: AsyncSession = Depends(get_db)
):
    deck = await deck_service.create_deck(session, TEST_USER_ID, topic_id, data)
    if not deck:
        raise HTTPException(status_code=404, detail="Topic not found")
    return DeckResponse.model_validate(deck)


@router.get("/decks/{deck_id}", response_model=DeckDetailResponse)
async def get_deck(deck_id: str, session: AsyncSession = Depends(get_db)):
    result = await deck_service.get_deck(session, TEST_USER_ID, deck_id)
    if not result:
        raise HTTPException(status_code=404, detail="Deck not found")
    deck, topic_title = result
    return DeckDetailResponse(
        id=deck.id,
        topic_id=deck.topic_id,
        focus_prompt=deck.focus_prompt,
        generation_number=deck.generation_number,
        card_count=deck.card_count,
        status=deck.status,
        parent_deck_id=deck.parent_deck_id,
        created_at=deck.created_at,
        topic_title=topic_title,
        cards=[CardResponse.model_validate(c) for c in deck.cards],
    )


@router.delete("/decks/{deck_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_deck(deck_id: str, session: AsyncSession = Depends(get_db)):
    deleted = await deck_service.delete_deck(session, TEST_USER_ID, deck_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Deck not found")
