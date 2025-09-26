from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.content import GeneratedContent
from ...schemas.content import ContentGenerate, ContentResponse
from ...services.content import ContentService

router = APIRouter()


@router.post("/generate", response_model=ContentResponse)
async def generate_content(
    content_request: ContentGenerate,
    db: AsyncSession = Depends(get_db),
) -> GeneratedContent:
    """Generate new content using AI agents."""
    content_service = ContentService(db)

    try:
        return await content_service.generate_content(content_request)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Content generation failed: {str(e)}",
        ) from None


@router.get("/band/{band_id}", response_model=list[ContentResponse])
async def list_band_content(
    band_id: int,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> list[GeneratedContent]:
    """List all content for a specific band."""
    content_service = ContentService(db)
    return await content_service.get_by_band(band_id, skip=skip, limit=limit)


@router.get("/{content_id}", response_model=ContentResponse)
async def get_content(
    content_id: int,
    db: AsyncSession = Depends(get_db),
) -> GeneratedContent:
    """Get specific content by ID."""
    content_service = ContentService(db)
    content = await content_service.get(content_id)
    if not content:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
    return content


@router.post("/{content_id}/feedback")
async def submit_feedback(
    content_id: int,
    feedback: str,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Submit feedback for generated content."""
    content_service = ContentService(db)
    success = await content_service.add_feedback(content_id, feedback)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
    return {"message": "Feedback submitted successfully"}


@router.delete("/{content_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_content(
    content_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete content."""
    content_service = ContentService(db)
    success = await content_service.delete(content_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Content not found"
        )
