from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.topic import TopicCreate, TopicResponse, TopicDetailResponse
from app.schemas.deck import DeckResponse
from app.services import topic_service

TEST_USER_ID = "test-user-id"

router = APIRouter(prefix="/topics", tags=["topics"])


@router.post("", response_model=TopicResponse, status_code=status.HTTP_201_CREATED)
async def create_topic(data: TopicCreate, session: AsyncSession = Depends(get_db)):
    topic, deck_count = await topic_service.create_topic(session, TEST_USER_ID, data)
    return TopicResponse(
        id=topic.id,
        title=topic.title,
        prompt_text=topic.prompt_text,
        prompt_image_s3_key=topic.prompt_image_s3_key,
        status=topic.status,
        created_at=topic.created_at,
        deck_count=deck_count,
    )


@router.get("", response_model=list[TopicResponse])
async def list_topics(
    limit: int = 20, offset: int = 0, session: AsyncSession = Depends(get_db)
):
    rows = await topic_service.list_topics(session, TEST_USER_ID, limit, offset)
    return [
        TopicResponse(
            id=row["topic"].id,
            title=row["topic"].title,
            prompt_text=row["topic"].prompt_text,
            prompt_image_s3_key=row["topic"].prompt_image_s3_key,
            status=row["topic"].status,
            created_at=row["topic"].created_at,
            deck_count=row["deck_count"],
        )
        for row in rows
    ]


@router.get("/{topic_id}", response_model=TopicDetailResponse)
async def get_topic(topic_id: str, session: AsyncSession = Depends(get_db)):
    topic = await topic_service.get_topic(session, TEST_USER_ID, topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    return TopicDetailResponse(
        id=topic.id,
        title=topic.title,
        prompt_text=topic.prompt_text,
        prompt_image_s3_key=topic.prompt_image_s3_key,
        status=topic.status,
        created_at=topic.created_at,
        deck_count=len(topic.decks),
        decks=[DeckResponse.model_validate(d) for d in topic.decks],
    )


@router.delete("/{topic_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_topic(topic_id: str, session: AsyncSession = Depends(get_db)):
    deleted = await topic_service.delete_topic(session, TEST_USER_ID, topic_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Topic not found")
