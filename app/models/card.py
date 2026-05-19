import uuid
from datetime import datetime, timezone

from sqlalchemy import String, Integer, DateTime, ForeignKey, UniqueConstraint, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Card(Base):
    __tablename__ = "cards"
    __table_args__ = (UniqueConstraint("deck_id", "position"),)

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    deck_id: Mapped[str] = mapped_column(String, ForeignKey("decks.id", ondelete="CASCADE"), nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    card_type: Mapped[str] = mapped_column(String, nullable=False, default="text")
    content: Mapped[dict] = mapped_column(JSON, nullable=False)
    background_asset_id: Mapped[str | None] = mapped_column(String, ForeignKey("media_assets.id", ondelete="SET NULL"), nullable=True)
    voiceover_asset_id: Mapped[str | None] = mapped_column(String, ForeignKey("media_assets.id", ondelete="SET NULL"), nullable=True)
    duration_ms: Mapped[int] = mapped_column(Integer, nullable=False, default=8000)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    deck: Mapped["Deck"] = relationship("Deck", back_populates="cards")
    background_asset: Mapped["MediaAsset | None"] = relationship(
        "MediaAsset",
        foreign_keys=[background_asset_id],
    )
    voiceover_asset: Mapped["MediaAsset | None"] = relationship(
        "MediaAsset",
        foreign_keys=[voiceover_asset_id],
    )
