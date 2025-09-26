from typing import TYPE_CHECKING

from sqlalchemy import JSON, Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .content import GeneratedContent
    from .tone import ToneOfVoice
    from .user import User


class Band(BaseModel):
    __tablename__ = "bands"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    tribute_to: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )  # Keep for backward compatibility
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    usp: Mapped[str | None] = mapped_column(Text, nullable=True)
    vision: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Enhanced attributes
    genre: Mapped[str | None] = mapped_column(String(100), nullable=True)
    style_tags: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)

    # Contact & Links
    website_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # Social Media
    social_links: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )  # {"facebook": "url", "instagram": "url"}

    # Tone Analysis
    analyzed_tone: Mapped[dict | None] = mapped_column(
        JSON, nullable=True
    )  # AI-analyzed tone profile
    tone_sources: Mapped[list[str] | None] = mapped_column(
        JSON, nullable=True
    )  # URLs/documents used for analysis
    tone_analysis_date: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # Brand Guidelines
    brand_guidelines: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Foreign keys
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    # Relationships
    owner: Mapped["User"] = relationship("User", back_populates="bands")
    websites: Mapped[list["BandWebsite"]] = relationship(
        "BandWebsite",
        back_populates="band",
        cascade="all, delete-orphan",
    )
    documents: Mapped[list["BandDocument"]] = relationship(
        "BandDocument",
        back_populates="band",
        cascade="all, delete-orphan",
    )
    generated_content: Mapped[list["GeneratedContent"]] = relationship(
        "GeneratedContent",
        back_populates="band",
        cascade="all, delete-orphan",
    )
    tones: Mapped[list["ToneOfVoice"]] = relationship(
        "ToneOfVoice", secondary="band_tone_associations", back_populates="bands"
    )


class BandWebsite(BaseModel):
    __tablename__ = "band_websites"

    id: Mapped[int] = mapped_column(primary_key=True)
    band_id: Mapped[int] = mapped_column(ForeignKey("bands.id"))
    url: Mapped[str] = mapped_column(String(500))
    website_type: Mapped[str] = mapped_column(
        String(50)
    )  # main, inspiration, competitor, social
    scraped_content: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    analysis_results: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    band: Mapped["Band"] = relationship("Band", back_populates="websites")


class BandDocument(BaseModel):
    __tablename__ = "band_documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    band_id: Mapped[int] = mapped_column(ForeignKey("bands.id"))
    filename: Mapped[str] = mapped_column(String(255))
    document_type: Mapped[str] = mapped_column(
        String(50)
    )  # bio, branding, statistics, etc
    file_path: Mapped[str] = mapped_column(String(500))
    content_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    document_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    embeddings_stored: Mapped[bool] = mapped_column(default=False)

    # Relationships
    band: Mapped["Band"] = relationship("Band", back_populates="documents")
