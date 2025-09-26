from pydantic import BaseModel


class ContentGenerate(BaseModel):
    band_id: int
    category_id: int
    topic: str
    language: str = "dutch"  # dutch or english
    parameters: dict | None = None


class ContentResponse(BaseModel):
    id: int
    band_id: int
    category_id: int
    topic: str
    content_dutch: str
    content_english: str | None = None
    parameters_used: dict
    agent_chain: list[dict]
    generation_metrics: dict
    status: str
    feedback: str | None = None

    class Config:
        from_attributes = True
