from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.band import Band
from ...schemas.band import BandCreate, BandResponse, BandUpdate
from ...services.band import BandService

router = APIRouter()


@router.get("/", response_model=list[BandResponse])
async def list_bands(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
) -> list[Band]:
    """List all bands."""
    band_service = BandService(db)
    return await band_service.get_all(skip=skip, limit=limit)


@router.get("/{band_id}", response_model=BandResponse)
async def get_band(
    band_id: int,
    db: AsyncSession = Depends(get_db),
) -> Band:
    """Get specific band by ID."""
    band_service = BandService(db)
    band = await band_service.get(band_id)
    if not band:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Band not found"
        )
    return band


@router.post("/", response_model=BandResponse)
async def create_band(
    band_data: BandCreate,
    db: AsyncSession = Depends(get_db),
) -> Band:
    """Create new band."""
    band_service = BandService(db)
    return await band_service.create(band_data)


@router.patch("/{band_id}", response_model=BandResponse)
async def update_band(
    band_id: int,
    band_data: BandUpdate,
    db: AsyncSession = Depends(get_db),
) -> Band:
    """Update band information."""
    band_service = BandService(db)
    band = await band_service.update(band_id, band_data)
    if not band:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Band not found"
        )
    return band


@router.delete("/{band_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_band(
    band_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete band."""
    band_service = BandService(db)
    success = await band_service.delete(band_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Band not found"
        )
