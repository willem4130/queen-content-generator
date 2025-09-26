from typing import TYPE_CHECKING

from sqlalchemy import JSON, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .content import GeneratedContent


class PostCategory(BaseModel):
    __tablename__ = "post_categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    parameters: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    templates: Mapped[list["PostTemplate"]] = relationship(
        "PostTemplate",
        back_populates="category",
        cascade="all, delete-orphan",
    )
    generated_content: Mapped[list["GeneratedContent"]] = relationship(
        "GeneratedContent",
        back_populates="category",
    )


class PostTemplate(BaseModel):
    __tablename__ = "post_templates"

    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("post_categories.id"))
    name: Mapped[str] = mapped_column(String(255))
    framework: Mapped[dict] = mapped_column(JSON)
    parameters: Mapped[dict] = mapped_column(JSON)
    example_posts: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    category: Mapped["PostCategory"] = relationship(
        "PostCategory",
        back_populates="templates",
    )
