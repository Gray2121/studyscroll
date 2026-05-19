from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.interaction import Interaction
from app.schemas.interaction import InteractionCreate

TEST_USER_ID = "test-user-id"

router = APIRouter(tags=["interactions"])


@router.post("/interactions", status_code=status.HTTP_201_CREATED)
async def log_interaction(data: InteractionCreate, session: AsyncSession = Depends(get_db)):
    interaction = Interaction(
        user_id=TEST_USER_ID,
        deck_id=data.deck_id,
        card_id=data.card_id,
        event_type=data.event_type,
    )
    session.add(interaction)
    await session.commit()
    await session.refresh(interaction)
    return {"id": interaction.id}
