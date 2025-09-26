from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ...core.database import get_db
from ...models.agent_config import AgentConfiguration

router = APIRouter()


class AgentConfigRequest(BaseModel):
    name: str
    description: str = ""
    agent_type: str
    system_prompt: str
    model: str = "gpt-4o"
    temperature: float = 0.7
    max_tokens: int | None = None
    parameters: dict | None = None
    is_active: bool = True


class AgentConfigResponse(BaseModel):
    id: int
    name: str
    description: str
    agent_type: str
    system_prompt: str
    model: str
    temperature: float
    max_tokens: int | None
    parameters: dict | None
    is_active: bool

    class Config:
        from_attributes = True


@router.get("/", response_model=list[AgentConfigResponse])
async def get_agents(
    session: AsyncSession = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
):
    """Get all agent configurations"""
    result = await session.execute(
        select(AgentConfiguration)
        .offset(skip)
        .limit(limit)
        .order_by(AgentConfiguration.created_at.desc())
    )
    return result.scalars().all()


@router.get("/{agent_id}", response_model=AgentConfigResponse)
async def get_agent(
    agent_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Get a specific agent configuration"""
    result = await session.execute(
        select(AgentConfiguration).where(AgentConfiguration.id == agent_id)
    )
    agent = result.scalar_one_or_none()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent


@router.post("/", response_model=AgentConfigResponse)
async def create_agent(
    agent: AgentConfigRequest,
    session: AsyncSession = Depends(get_db),
):
    """Create a new agent configuration"""
    # Check if agent with same name exists
    existing = await session.execute(
        select(AgentConfiguration).where(AgentConfiguration.name == agent.name)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=400, detail="Agent with this name already exists"
        )

    db_agent = AgentConfiguration(
        name=agent.name,
        description=agent.description,
        agent_type=agent.agent_type,
        system_prompt=agent.system_prompt,
        model=agent.model,
        temperature=agent.temperature,
        max_tokens=agent.max_tokens,
        parameters=agent.parameters,
        is_active=agent.is_active,
    )
    session.add(db_agent)
    await session.commit()
    await session.refresh(db_agent)
    return db_agent


@router.put("/{agent_id}", response_model=AgentConfigResponse)
async def update_agent(
    agent_id: int,
    agent: AgentConfigRequest,
    session: AsyncSession = Depends(get_db),
):
    """Update an agent configuration"""
    result = await session.execute(
        select(AgentConfiguration).where(AgentConfiguration.id == agent_id)
    )
    db_agent = result.scalar_one_or_none()
    if not db_agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    # Update fields
    db_agent.name = agent.name
    db_agent.description = agent.description
    db_agent.agent_type = agent.agent_type
    db_agent.system_prompt = agent.system_prompt
    db_agent.model = agent.model
    db_agent.temperature = agent.temperature
    db_agent.max_tokens = agent.max_tokens
    db_agent.parameters = agent.parameters
    db_agent.is_active = agent.is_active

    await session.commit()
    await session.refresh(db_agent)
    return db_agent


@router.delete("/{agent_id}", status_code=204)
async def delete_agent(
    agent_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Delete an agent configuration"""
    result = await session.execute(
        select(AgentConfiguration).where(AgentConfiguration.id == agent_id)
    )
    agent = result.scalar_one_or_none()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    await session.delete(agent)
    await session.commit()


@router.post("/{agent_id}/toggle")
async def toggle_agent_status(
    agent_id: int,
    session: AsyncSession = Depends(get_db),
):
    """Toggle an agent's active status"""
    result = await session.execute(
        select(AgentConfiguration).where(AgentConfiguration.id == agent_id)
    )
    agent = result.scalar_one_or_none()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    agent.is_active = not agent.is_active
    await session.commit()
    await session.refresh(agent)
    return {"is_active": agent.is_active}
