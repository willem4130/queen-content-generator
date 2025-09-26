"""Agent configuration models for storing agent settings and prompts."""

from typing import TYPE_CHECKING

from sqlalchemy import JSON, Boolean, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .user import User


class AgentConfiguration(BaseModel):
    """Agent configuration with custom prompts and settings."""

    __tablename__ = "agent_configurations"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    description: Mapped[str] = mapped_column(Text)
    agent_type: Mapped[str] = mapped_column(
        String(50)
    )  # writer, researcher, quality, translator

    # AI Model Configuration
    model: Mapped[str] = mapped_column(String(100), default="openai/gpt-4o-mini")
    temperature: Mapped[float] = mapped_column(Float, default=0.7)
    max_tokens: Mapped[int] = mapped_column(default=2000)

    # Custom Prompts
    system_prompt: Mapped[str] = mapped_column(Text)
    instruction_template: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Advanced Settings
    parameters: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)

    # Foreign keys
    owner_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

    # Relationships
    owner: Mapped["User | None"] = relationship(
        "User", back_populates="agent_configurations"
    )
