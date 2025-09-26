from typing import TYPE_CHECKING, Optional

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .analytics import ContentPerformance
    from .band import Band
    from .template import PostCategory


class GeneratedContent(BaseModel):
    __tablename__ = "generated_content"

    id: Mapped[int] = mapped_column(primary_key=True)
    band_id: Mapped[int] = mapped_column(ForeignKey("bands.id"))
    category_id: Mapped[int] = mapped_column(ForeignKey("post_categories.id"))

    # Content
    topic: Mapped[str] = mapped_column(String(500))
    content_dutch: Mapped[str] = mapped_column(Text)
    content_english: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Metadata
    parameters_used: Mapped[dict] = mapped_column(JSON)
    agent_chain: Mapped[list[dict]] = mapped_column(JSON)  # Which agents were used
    generation_metrics: Mapped[dict] = mapped_column(JSON)  # tokens, time, etc

    # Status
    status: Mapped[str] = mapped_column(
        String(50), default="draft"
    )  # draft, approved, published
    feedback: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    band: Mapped["Band"] = relationship("Band", back_populates="generated_content")
    category: Mapped["PostCategory"] = relationship(
        "PostCategory", back_populates="generated_content"
    )
    performance: Mapped[Optional["ContentPerformance"]] = relationship(
        "ContentPerformance",
        back_populates="content",
        uselist=False,
        cascade="all, delete-orphan",
    )
