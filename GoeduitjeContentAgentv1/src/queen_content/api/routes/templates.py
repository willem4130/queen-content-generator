from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.template import PostCategory, PostTemplate
from ...schemas.template import (
    PostCategoryCreate,
    PostCategoryResponse,
    PostTemplateCreate,
    PostTemplateResponse,
)
from ...services.template import TemplateService

router = APIRouter()


@router.get("/categories", response_model=list[PostCategoryResponse])
async def list_categories(
    db: AsyncSession = Depends(get_db),
) -> list[PostCategory]:
    """List all post categories."""
    template_service = TemplateService(db)
    return await template_service.get_all_categories()


@router.post("/categories", response_model=PostCategoryResponse)
async def create_category(
    category_data: PostCategoryCreate,
    db: AsyncSession = Depends(get_db),
) -> PostCategory:
    """Create new post category."""
    template_service = TemplateService(db)
    return await template_service.create_category(category_data)


@router.get("/", response_model=list[PostTemplateResponse])
async def list_templates(
    category_id: int | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[PostTemplate]:
    """List all templates, optionally filtered by category."""
    template_service = TemplateService(db)
    return await template_service.get_all_templates(category_id=category_id)


@router.get("/{template_id}", response_model=PostTemplateResponse)
async def get_template(
    template_id: int,
    db: AsyncSession = Depends(get_db),
) -> PostTemplate:
    """Get specific template by ID."""
    template_service = TemplateService(db)
    template = await template_service.get_template(template_id)
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Template not found"
        )
    return template


@router.post("/", response_model=PostTemplateResponse)
async def create_template(
    template_data: PostTemplateCreate,
    db: AsyncSession = Depends(get_db),
) -> PostTemplate:
    """Create new post template."""
    template_service = TemplateService(db)
    return await template_service.create_template(template_data)


@router.delete("/{template_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_template(
    template_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete template."""
    template_service = TemplateService(db)
    success = await template_service.delete_template(template_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Template not found"
        )
