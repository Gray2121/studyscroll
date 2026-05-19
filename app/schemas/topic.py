from datetime import datetime
from pydantic import BaseModel, ConfigDict

from app.schemas.deck import DeckResponse


class TopicCreate(BaseModel):
    title: str
    prompt_text: str | None = None


class TopicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    prompt_text: str | None
    prompt_image_s3_key: str | None
    status: str
    created_at: datetime
    deck_count: int


class TopicDetailResponse(TopicResponse):
    decks: list[DeckResponse]
