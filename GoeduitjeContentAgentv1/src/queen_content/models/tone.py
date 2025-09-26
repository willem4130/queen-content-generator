"""Tone of voice models for managing content styles and personalities."""

from typing import TYPE_CHECKING

from sqlalchemy import JSON, Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .band import Band
    from .user import User


class ToneOfVoice(BaseModel):
    """Tone of voice configuration for content generation."""

    __tablename__ = "tone_of_voices"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    description: Mapped[str] = mapped_column(Text)

    # Style Attributes
    formality_level: Mapped[str] = mapped_column(
        String(50)
    )  # formal, casual, professional
    energy_level: Mapped[str] = mapped_column(String(50))  # high, medium, low
    personality_traits: Mapped[list[str]] = mapped_column(
        JSON
    )  # ["friendly", "authoritative", "playful"]

    # Content Guidance
    prompt_template: Mapped[str] = mapped_column(Text)  # Template for AI prompts
    vocabulary_style: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )  # simple, technical, mixed
    sentence_structure: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )  # short, varied, complex

    # Examples and Guidelines
    example_outputs: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    do_guidelines: Mapped[list[str] | None] = mapped_column(
        JSON, nullable=True
    )  # Things to do
    dont_guidelines: Mapped[list[str] | None] = mapped_column(
        JSON, nullable=True
    )  # Things to avoid

    # Additional Parameters
    custom_parameters: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Foreign keys
    owner_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

    # Relationships
    owner: Mapped["User"] = relationship("User", back_populates="tones")
    bands: Mapped[list["Band"]] = relationship(
        "Band", secondary="band_tone_associations", back_populates="tones"
    )


class BandToneAssociation(BaseModel):
    """Association table for bands and tones."""

    __tablename__ = "band_tone_associations"

    band_id: Mapped[int] = mapped_column(ForeignKey("bands.id"), primary_key=True)
    tone_id: Mapped[int] = mapped_column(
        ForeignKey("tone_of_voices.id"), primary_key=True
    )
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False)
    context: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )  # social, email, formal
