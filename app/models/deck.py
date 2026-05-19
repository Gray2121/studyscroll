import uuid
from datetime import datetime, timezone

from sqlalchemy import String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Deck(Base):
    __tablename__ = "decks"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    topic_id: Mapped[str] = mapped_column(String, ForeignKey("topics.id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    parent_deck_id: Mapped[str | None] = mapped_column(String, ForeignKey("decks.id", ondelete="SET NULL"), nullable=True)
    focus_prompt: Mapped[str | None] = mapped_column(String, nullable=True)
    generation_number: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    card_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    status: Mapped[str] = mapped_column(String, nullable=False, default="generating")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    topic: Mapped["Topic"] = relationship("Topic", back_populates="decks")
    user: Mapped["User"] = relationship("User", back_populates="decks")
    parent_deck: Mapped["Deck | None"] = relationship(
        "Deck",
        back_populates="child_decks",
        remote_side="Deck.id",
        foreign_keys=[parent_deck_id],
    )
    child_decks: Mapped[list["Deck"]] = relationship("Deck", back_populates="parent_deck", foreign_keys="Deck.parent_deck_id")
    cards: Mapped[list["Card"]] = relationship("Card", back_populates="deck", cascade="all, delete-orphan")
    quizzes: Mapped[list["Quiz"]] = relationship("Quiz", back_populates="deck", cascade="all, delete-orphan")
    generation_jobs: Mapped[list["GenerationJob"]] = relationship("GenerationJob", back_populates="deck")
