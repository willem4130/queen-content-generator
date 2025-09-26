from typing import TYPE_CHECKING

from sqlalchemy import JSON, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .content import GeneratedContent


class Analytics(BaseModel):
    __tablename__ = "analytics"

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[str] = mapped_column(String(50))  # facebook, instagram, etc
    data_type: Mapped[str] = mapped_column(String(50))  # post, story, reel, etc
    raw_data: Mapped[dict] = mapped_column(JSON)
    processed_insights: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    embeddings_stored: Mapped[bool] = mapped_column(default=False)


class ContentPerformance(BaseModel):
    __tablename__ = "content_performance"

    id: Mapped[int] = mapped_column(primary_key=True)
    content_id: Mapped[int] = mapped_column(
        ForeignKey("generated_content.id"), unique=True
    )

    # Metrics
    platform: Mapped[str] = mapped_column(String(50))
    impressions: Mapped[int | None] = mapped_column(Integer, nullable=True)
    reach: Mapped[int | None] = mapped_column(Integer, nullable=True)
    engagement: Mapped[int | None] = mapped_column(Integer, nullable=True)
    likes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    comments: Mapped[int | None] = mapped_column(Integer, nullable=True)
    shares: Mapped[int | None] = mapped_column(Integer, nullable=True)
    engagement_rate: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Additional data
    audience_data: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    best_performing_time: Mapped[str | None] = mapped_column(String(20), nullable=True)

    # Relationships
    content: Mapped["GeneratedContent"] = relationship(
        "GeneratedContent",
        back_populates="performance",
    )
