import httpx
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.user import SystemSettings

router = APIRouter()


class SystemSettingsRequest(BaseModel):
    openrouter_api_key: str | None = None
    default_model: str = "gpt-4o"
    rate_limit: int = 60
    cache_minutes: int = 30
    content_moderation: bool = True
    session_timeout: int = 60
    auto_save: bool = True


class SystemSettingsResponse(BaseModel):
    id: int
    openrouter_api_key_masked: str  # Only show last 4 chars
    default_model: str
    rate_limit: int
    cache_minutes: int
    content_moderation: bool
    session_timeout: int
    auto_save: bool

    class Config:
        from_attributes = True


@router.get("/system", response_model=SystemSettingsResponse)
async def get_system_settings(
    session: AsyncSession = Depends(get_db),
):
    """Get system settings"""
    result = await session.execute(select(SystemSettings).limit(1))
    settings = result.scalar_one_or_none()

    # Create default settings if none exist
    if not settings:
        settings = SystemSettings(
            openrouter_api_key="",
            settings_data={
                "default_model": "gpt-4o",
                "rate_limit": 60,
                "cache_minutes": 30,
                "content_moderation": True,
                "session_timeout": 60,
                "auto_save": True,
            },
        )
        session.add(settings)
        await session.commit()
        await session.refresh(settings)

    # Mask API key for response
    masked_key = ""
    if settings.openrouter_api_key:
        key_length = len(settings.openrouter_api_key)
        if key_length > 4:
            masked_key = "*" * (key_length - 4) + settings.openrouter_api_key[-4:]
        else:
            masked_key = "*" * key_length

    settings_data = settings.settings_data or {}
    return SystemSettingsResponse(
        id=settings.id,
        openrouter_api_key_masked=masked_key,
        default_model=settings_data.get("default_model", "gpt-4o"),
        rate_limit=settings_data.get("rate_limit", 60),
        cache_minutes=settings_data.get("cache_minutes", 30),
        content_moderation=settings_data.get("content_moderation", True),
        session_timeout=settings_data.get("session_timeout", 60),
        auto_save=settings_data.get("auto_save", True),
    )


@router.put("/system", response_model=SystemSettingsResponse)
async def update_system_settings(
    settings_request: SystemSettingsRequest,
    session: AsyncSession = Depends(get_db),
):
    """Update system settings"""
    result = await session.execute(select(SystemSettings).limit(1))
    settings = result.scalar_one_or_none()

    if not settings:
        # Create new settings
        settings = SystemSettings(
            openrouter_api_key=settings_request.openrouter_api_key or "",
            settings_data={},
        )
        session.add(settings)

    # Update API key only if provided (not None)
    if settings_request.openrouter_api_key is not None:
        settings.openrouter_api_key = settings_request.openrouter_api_key

    # Update other settings
    settings.settings_data = {
        "default_model": settings_request.default_model,
        "rate_limit": settings_request.rate_limit,
        "cache_minutes": settings_request.cache_minutes,
        "content_moderation": settings_request.content_moderation,
        "session_timeout": settings_request.session_timeout,
        "auto_save": settings_request.auto_save,
    }

    await session.commit()
    await session.refresh(settings)

    # Mask API key for response
    masked_key = ""
    if settings.openrouter_api_key:
        key_length = len(settings.openrouter_api_key)
        if key_length > 4:
            masked_key = "*" * (key_length - 4) + settings.openrouter_api_key[-4:]
        else:
            masked_key = "*" * key_length

    return SystemSettingsResponse(
        id=settings.id,
        openrouter_api_key_masked=masked_key,
        default_model=settings.settings_data.get("default_model", "gpt-4o"),
        rate_limit=settings.settings_data.get("rate_limit", 60),
        cache_minutes=settings.settings_data.get("cache_minutes", 30),
        content_moderation=settings.settings_data.get("content_moderation", True),
        session_timeout=settings.settings_data.get("session_timeout", 60),
        auto_save=settings.settings_data.get("auto_save", True),
    )


@router.post("/system/validate-api-key")
async def validate_api_key(
    api_key: str,
    session: AsyncSession = Depends(get_db),
):
    """Validate an OpenRouter API key"""

    # Test the API key with OpenRouter
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient() as client:
            # Try to get available models from OpenRouter
            response = await client.get(
                "https://openrouter.ai/api/v1/models",
                headers=headers,
                timeout=10.0,
            )

        if response.status_code == 200:
            models = response.json()
            return {
                "valid": True,
                "message": "API key is valid",
                "available_models": len(models.get("data", [])),
            }
        if response.status_code == 401:
            return {
                "valid": False,
                "message": "Invalid API key",
            }
        return {
            "valid": False,
            "message": f"Unexpected response: {response.status_code}",
        }
    except httpx.RequestError as e:
        return {
            "valid": False,
            "message": f"Connection error: {str(e)}",
        }
    except Exception as e:
        return {
            "valid": False,
            "message": f"Validation error: {str(e)}",
        }


@router.get("/available-models")
async def get_available_models(
    session: AsyncSession = Depends(get_db),
):
    """Get list of available models from OpenRouter"""
    # Get API key from settings
    result = await session.execute(select(SystemSettings).limit(1))
    settings = result.scalar_one_or_none()

    if not settings or not settings.openrouter_api_key:
        raise HTTPException(status_code=400, detail="OpenRouter API key not configured")

    headers = {
        "Authorization": f"Bearer {settings.openrouter_api_key}",
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://openrouter.ai/api/v1/models",
                headers=headers,
                timeout=10.0,
            )

        if response.status_code == 200:
            models_data = response.json()
            # Filter and format models using list comprehension
            models = [
                {
                    "id": model.get("id"),
                    "name": model.get("name", model.get("id")),
                    "context_length": model.get("context_length"),
                    "pricing": model.get("pricing"),
                }
                for model in models_data.get("data", [])
            ]
            return {"models": models}
        raise HTTPException(
            status_code=response.status_code,
            detail="Failed to fetch models from OpenRouter",
        )
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=500, detail=f"Connection error: {str(e)}"
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error fetching models: {str(e)}"
        ) from e
