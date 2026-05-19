from pydantic import BaseModel


class InteractionCreate(BaseModel):
    deck_id: str | None = None
    card_id: str | None = None
    event_type: str
