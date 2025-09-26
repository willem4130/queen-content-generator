from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.tone import ToneOfVoice

router = APIRouter()


class ToneRequest(BaseModel):
    name: str
    description: str
    formality_level: str = "professional"
    energy_level: str = "medium"
    personality_traits: list[str] | None = None
    prompt_template: str
    vocabulary_style: str | None = None
    sentence_structure: str | None = None
    example_outputs: list[str] | None = None
    do_guidelines: list[str] | None = None
    dont_guidelines: list[str] | None = None
    custom_parameters: dict | None = None
    is_active: bool = True


class ToneResponse(BaseModel):
    id: int
    name: str
    description: str
    formality_level: str
    energy_level: str
    personality_traits: list[str] | None
    prompt_template: str
    vocabulary_style: str | None
    sentence_structure: str | None
    example_outputs: list[str] | None
    do_guidelines: list[str] | None
    dont_guidelines: list[str] | None
    custom_parameters: dict | None
    is_active: bool

    class Config:
        from_attributes = True


@router.get("/", response_model=list[ToneResponse])
async def get_tones(
    session: AsyncSession = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    active_only: bool = False,
):
    """Get all tone of voice configurations"""
    query = select(ToneOfVoice)
    if active_only:
        query = query.where(ToneOfVoice.is_active)
    query = query.offset(skip).limit(limit).order_by(ToneOfVoice.created_at.desc())

    result = await session.execute(query)
    return result.scalars().all()


@router.get("/{tone_id}", response_model=ToneResponse)
async def get_tone(
    tone_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Get a specific tone of voice configuration"""
    result = await session.execute(select(ToneOfVoice).where(ToneOfVoice.id == tone_id))
    tone = result.scalar_one_or_none()
    if not tone:
        raise HTTPException(status_code=404, detail="Tone not found")
    return tone


@router.post("/", response_model=ToneResponse)
async def create_tone(
    tone: ToneRequest,
    session: AsyncSession = Depends(get_db),
):
    """Create a new tone of voice configuration"""
    # Check if tone with same name exists
    existing = await session.execute(
        select(ToneOfVoice).where(ToneOfVoice.name == tone.name)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400, detail="Tone with this name already exists"
        )

    db_tone = ToneOfVoice(
        name=tone.name,
        description=tone.description,
        formality_level=tone.formality_level,
        energy_level=tone.energy_level,
        personality_traits=tone.personality_traits,
        prompt_template=tone.prompt_template,
        vocabulary_style=tone.vocabulary_style,
        sentence_structure=tone.sentence_structure,
        example_outputs=tone.example_outputs,
        do_guidelines=tone.do_guidelines,
        dont_guidelines=tone.dont_guidelines,
        custom_parameters=tone.custom_parameters,
        is_active=tone.is_active,
    )
    session.add(db_tone)
    await session.commit()
    await session.refresh(db_tone)
    return db_tone


@router.put("/{tone_id}", response_model=ToneResponse)
async def update_tone(
    tone_id: int,
    tone: ToneRequest,
    session: AsyncSession = Depends(get_db),
):
    """Update a tone of voice configuration"""
    result = await session.execute(select(ToneOfVoice).where(ToneOfVoice.id == tone_id))
    db_tone = result.scalar_one_or_none()
    if not db_tone:
        raise HTTPException(status_code=404, detail="Tone not found")

    # Update fields
    db_tone.name = tone.name
    db_tone.description = tone.description
    db_tone.formality_level = tone.formality_level
    db_tone.energy_level = tone.energy_level
    db_tone.personality_traits = tone.personality_traits
    db_tone.prompt_template = tone.prompt_template
    db_tone.vocabulary_style = tone.vocabulary_style
    db_tone.sentence_structure = tone.sentence_structure
    db_tone.example_outputs = tone.example_outputs
    db_tone.do_guidelines = tone.do_guidelines
    db_tone.dont_guidelines = tone.dont_guidelines
    db_tone.custom_parameters = tone.custom_parameters
    db_tone.is_active = tone.is_active

    await session.commit()
    await session.refresh(db_tone)
    return db_tone


@router.delete("/{tone_id}", status_code=204)
async def delete_tone(
    tone_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Delete a tone of voice configuration"""
    result = await session.execute(select(ToneOfVoice).where(ToneOfVoice.id == tone_id))
    tone = result.scalar_one_or_none()
    if not tone:
        raise HTTPException(status_code=404, detail="Tone not found")

    await session.delete(tone)
    await session.commit()


@router.post("/{tone_id}/toggle")
async def toggle_tone_status(
    tone_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Toggle a tone's active status"""
    result = await session.execute(select(ToneOfVoice).where(ToneOfVoice.id == tone_id))
    tone = result.scalar_one_or_none()
    if not tone:
        raise HTTPException(status_code=404, detail="Tone not found")

    tone.is_active = not tone.is_active
    await session.commit()
    await session.refresh(tone)
    return {"is_active": tone.is_active}


@router.post("/{tone_id}/duplicate")
async def duplicate_tone(
    tone_id: int,
    new_name: str,
    session: AsyncSession = Depends(get_db),
):
    """Duplicate an existing tone with a new name"""
    # Get original tone
    result = await session.execute(select(ToneOfVoice).where(ToneOfVoice.id == tone_id))
    original = result.scalar_one_or_none()
    if not original:
        raise HTTPException(status_code=404, detail="Original tone not found")

    # Check if new name exists
    existing = await session.execute(
        select(ToneOfVoice).where(ToneOfVoice.name == new_name)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400, detail="Tone with this name already exists"
        )

    # Create duplicate
    duplicate = ToneOfVoice(
        name=new_name,
        description=f"Duplicate of {original.name}: {original.description}",
        formality_level=original.formality_level,
        energy_level=original.energy_level,
        personality_traits=original.personality_traits,
        prompt_template=original.prompt_template,
        vocabulary_style=original.vocabulary_style,
        sentence_structure=original.sentence_structure,
        example_outputs=original.example_outputs,
        do_guidelines=original.do_guidelines,
        dont_guidelines=original.dont_guidelines,
        custom_parameters=original.custom_parameters,
        is_active=False,  # Start as inactive
    )
    session.add(duplicate)
    await session.commit()
    await session.refresh(duplicate)
    return duplicate
