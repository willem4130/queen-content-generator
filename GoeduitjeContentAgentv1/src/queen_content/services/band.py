from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.band import Band
from ..schemas.band import BandCreate, BandUpdate


class BandService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get(self, band_id: int) -> Band | None:
        result = await self.db.execute(select(Band).where(Band.id == band_id))
        return result.scalar_one_or_none()

    async def get_all(self, skip: int = 0, limit: int = 100) -> list[Band]:
        result = await self.db.execute(select(Band).offset(skip).limit(limit))
        return list(result.scalars().all())

    async def create(self, band_data: BandCreate) -> Band:
        data = band_data.model_dump()
        # Handle description/tribute_to compatibility
        if data.get("description") and not data.get("tribute_to"):
            data["tribute_to"] = data["description"]

        # Filter out fields that don't exist in the Band model
        valid_fields = [
            "id",
            "name",
            "tribute_to",
            "bio",
            "usp",
            "vision",
            "genre",
            "style_tags",
            "website_url",
            "email",
            "phone",
            "social_links",
            "analyzed_tone",
            "tone_sources",
            "tone_analysis_date",
            "brand_guidelines",
            "is_active",
            "owner_id",
        ]
        filtered_data = {k: v for k, v in data.items() if k in valid_fields}

        band = Band(**filtered_data)
        self.db.add(band)
        await self.db.commit()
        await self.db.refresh(band)
        return band

    async def update(self, band_id: int, band_data: BandUpdate) -> Band | None:
        band = await self.get(band_id)
        if not band:
            return None

        update_data = band_data.model_dump(exclude_unset=True)
        # Handle description/tribute_to compatibility
        if update_data.get("description") and not update_data.get("tribute_to"):
            update_data["tribute_to"] = update_data["description"]

        for field, value in update_data.items():
            setattr(band, field, value)

        await self.db.commit()
        await self.db.refresh(band)
        return band

    async def delete(self, band_id: int) -> bool:
        band = await self.get(band_id)
        if not band:
            return False

        await self.db.delete(band)
        await self.db.commit()
        return True
