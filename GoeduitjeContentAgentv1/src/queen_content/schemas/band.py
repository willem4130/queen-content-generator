from pydantic import BaseModel


class BandBase(BaseModel):
    name: str
    tribute_to: str | None = None  # Keep for backward compatibility
    description: str | None = None  # New field for company description
    bio: str | None = None
    usp: str | None = None
    vision: str | None = None
    tone_of_voice: dict | None = None
    brand_guidelines: dict | None = None


class BandCreate(BaseModel):
    name: str
    tribute_to: str | None = None  # Keep for backward compatibility
    description: str | None = None  # New field for company description
    bio: str | None = None
    usp: str | None = None
    vision: str | None = None
    tone_of_voice: dict | None = None
    brand_guidelines: dict | None = None
    owner_id: int | None = (
        1  # Default to user 1 for now, will be set from current user in production
    )


class BandUpdate(BaseModel):
    name: str | None = None
    tribute_to: str | None = None  # Keep for backward compatibility
    description: str | None = None  # New field for company description
    bio: str | None = None
    usp: str | None = None
    vision: str | None = None
    tone_of_voice: dict | None = None
    brand_guidelines: dict | None = None


class BandResponse(BandBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True
