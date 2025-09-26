"""Standardized response schemas for all agents."""

from typing import Any

from pydantic import BaseModel, Field


class AgentMetrics(BaseModel):
    """Standard metrics included in all agent responses."""

    tokens: int = Field(default=0, description="Number of tokens used")
    cost: float = Field(default=0.0, description="Cost in USD for the operation")
    model: str = Field(default="", description="AI model used for processing")
    processing_time: float = Field(
        default=0.0, description="Processing time in seconds"
    )


class BaseAgentResponse(BaseModel):
    """Base response schema that all agents must inherit from."""

    agent_name: str = Field(description="Name of the agent that processed the request")
    status: str = Field(default="completed", description="Processing status")
    metrics: AgentMetrics = Field(default_factory=AgentMetrics)
    error: str | None = Field(
        default=None, description="Error message if processing failed"
    )


class ResearchAgentResponse(BaseAgentResponse):
    """Response schema for ResearchAgent."""

    agent_name: str = Field(default="ResearchAgent")
    summary: str = Field(description="Research summary")
    sources: list[str] = Field(default_factory=list, description="Data sources used")
    key_insights: list[str] = Field(
        default_factory=list, description="Key insights extracted"
    )


class WriterAgentResponse(BaseAgentResponse):
    """Response schema for WriterAgent."""

    agent_name: str = Field(default="WriterAgent")
    content: str = Field(description="Generated content")
    category: str = Field(description="Content category")
    word_count: int = Field(description="Number of words in content")


class TranslatorAgentResponse(BaseAgentResponse):
    """Response schema for TranslatorAgent."""

    agent_name: str = Field(default="TranslatorAgent")
    translation: str = Field(description="Translated content")
    source_language: str = Field(description="Source language code")
    target_language: str = Field(description="Target language code")
    word_count_source: int = Field(description="Word count of source content")
    word_count_target: int = Field(description="Word count of translated content")
    quality_check: dict[str, Any] = Field(
        default_factory=dict, description="Translation quality metrics"
    )


class QualityAgentResponse(BaseAgentResponse):
    """Response schema for QualityAgent."""

    agent_name: str = Field(default="QualityAgent")
    quality_score: int = Field(ge=1, le=10, description="Overall quality score (1-10)")
    refined_content_dutch: str = Field(description="Refined Dutch content")
    refined_content_english: str | None = Field(
        default=None, description="Refined English content (if applicable)"
    )
    quality_metrics: dict[str, Any] = Field(
        default_factory=dict, description="Detailed quality assessment metrics"
    )
    improvements_made: bool = Field(
        default=False, description="Whether content was improved during processing"
    )


class OrchestratorResponse(BaseAgentResponse):
    """Response schema for ContentOrchestrator."""

    agent_name: str = Field(default="ContentOrchestrator")
    content_dutch: str = Field(description="Final Dutch content")
    content_english: str | None = Field(
        default=None, description="Final English content (if requested)"
    )
    agent_chain: list[dict[str, Any]] = Field(
        default_factory=list, description="Chain of agents used in processing"
    )
    quality_metrics: dict[str, Any] = Field(
        default_factory=dict, description="Final quality assessment"
    )
    generation_metrics: dict[str, Any] = Field(
        default_factory=dict, description="Overall generation metrics"
    )
