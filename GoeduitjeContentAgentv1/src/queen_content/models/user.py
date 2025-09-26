from typing import TYPE_CHECKING

from sqlalchemy import JSON, Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .agent_config import AgentConfiguration
    from .band import Band
    from .tone import ToneOfVoice


class User(BaseModel):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False)

    # Relationships
    bands: Mapped[list["Band"]] = relationship(
        "Band",
        back_populates="owner",
        cascade="all, delete-orphan",
    )
    agent_configurations: Mapped[list["AgentConfiguration"]] = relationship(
        "AgentConfiguration",
        back_populates="owner",
        cascade="all, delete-orphan",
    )
    tones: Mapped[list["ToneOfVoice"]] = relationship(
        "ToneOfVoice",
        back_populates="owner",
        cascade="all, delete-orphan",
    )


class SystemSettings(BaseModel):
    __tablename__ = "system_settings"

    id: Mapped[int] = mapped_column(primary_key=True)
    openrouter_api_key: Mapped[str] = mapped_column(String(500), default="")
    settings_data: Mapped[dict | None] = mapped_column(JSON, nullable=True)
