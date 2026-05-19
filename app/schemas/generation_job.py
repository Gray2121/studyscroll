from datetime import datetime
from pydantic import BaseModel, ConfigDict


class GenerationJobResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    job_type: str
    deck_id: str | None
    quiz_id: str | None
    status: str
    started_at: datetime | None
    finished_at: datetime | None
    cost_cents: int
