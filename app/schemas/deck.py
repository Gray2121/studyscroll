from datetime import datetime
from pydantic import BaseModel, ConfigDict

from app.schemas.card import CardResponse


class DeckCreate(BaseModel):
    focus_prompt: str | None = None
    parent_deck_id: str | None = None


class DeckResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    topic_id: str
    focus_prompt: str | None
    generation_number: int
    card_count: int
    status: str
    parent_deck_id: str | None
    created_at: datetime


class DeckDetailResponse(DeckResponse):
    topic_title: str
    cards: list[CardResponse]
