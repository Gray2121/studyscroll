from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CardResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    position: int
    card_type: str
    content: dict
    duration_ms: int
    created_at: datetime
