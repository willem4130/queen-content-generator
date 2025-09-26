from typing import Any

from ..schemas.agent_response import OrchestratorResponse
from .base import BaseAgent
from .quality import QualityAgent
from .researcher import ResearchAgent
from .translator import TranslatorAgent
from .writer import WriterAgent


class ContentOrchestrator(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.research_agent = ResearchAgent()
        self.writer_agent = WriterAgent()
        self.translator_agent = TranslatorAgent()
        self.quality_agent = QualityAgent()

    async def process(
        self,
        band_id: int,
        category: str,
        topic: str,
        context: dict[str, Any],
        parameters: dict[str, Any],
    ) -> OrchestratorResponse:
        # Start timing
        self._start_timing()
        agent_chain = []

        try:
            # Step 1: Research
            research_result = await self.research_agent.process(
                band_id=band_id,
                topic=topic,
                context=context,
            )
            agent_chain.append(
                {
                    "agent": "ResearchAgent",
                    "status": research_result.status,
                    "output_summary": research_result.summary[:100] + "..."
                    if len(research_result.summary) > 100
                    else research_result.summary,
                    "processing_time": research_result.metrics.processing_time,
                }
            )

            # Step 2: Write content
            # Convert research result to dict for backward compatibility with writer
            research_data = {
                "summary": research_result.summary,
                "sources": research_result.sources,
                "key_insights": research_result.key_insights,
            }

            writing_result = await self.writer_agent.process(
                category=category,
                topic=topic,
                research_data=research_data,
                parameters=parameters,
                tone_of_voice=context.get("tone_of_voice"),
            )
            agent_chain.append(
                {
                    "agent": "WriterAgent",
                    "status": writing_result.status,
                    "output_summary": f"Generated {len(writing_result.content)} characters",
                    "processing_time": writing_result.metrics.processing_time,
                }
            )

            # Step 3: Translate if needed
            translation_result = None
            if parameters.get("include_english", False):
                translation_result = await self.translator_agent.process(
                    content=writing_result.content,
                    source_language="nl",
                    target_language="en",
                )
                agent_chain.append(
                    {
                        "agent": "TranslatorAgent",
                        "status": translation_result.status,
                        "output_summary": "Translated to English",
                        "processing_time": translation_result.metrics.processing_time,
                    }
                )

            # Step 4: Quality check
            quality_result = await self.quality_agent.process(
                content_dutch=writing_result.content,
                content_english=translation_result.translation
                if translation_result
                else None,
                category=category,
                parameters=parameters,
            )
            agent_chain.append(
                {
                    "agent": "QualityAgent",
                    "status": quality_result.status,
                    "output_summary": f"Score: {quality_result.quality_score}/10",
                    "processing_time": quality_result.metrics.processing_time,
                }
            )

            # Calculate total metrics
            total_tokens = sum(
                [
                    research_result.metrics.tokens,
                    writing_result.metrics.tokens,
                    translation_result.metrics.tokens if translation_result else 0,
                    quality_result.metrics.tokens,
                ]
            )

            total_cost = sum(
                [
                    research_result.metrics.cost,
                    writing_result.metrics.cost,
                    translation_result.metrics.cost if translation_result else 0,
                    quality_result.metrics.cost,
                ]
            )

            # Create mock generation result for metrics
            generation_result = {
                "tokens": total_tokens,
                "cost": total_cost,
                "model": self.model_name,
            }

            return OrchestratorResponse(
                content_dutch=quality_result.refined_content_dutch,
                content_english=quality_result.refined_content_english,
                agent_chain=agent_chain,
                quality_metrics=quality_result.quality_metrics,
                generation_metrics={
                    "tokens_used": total_tokens,
                    "total_cost": total_cost,
                    "model": self.model_name,
                },
                metrics=self._create_metrics(generation_result),
            )
        except Exception as e:
            return self._create_error_response(
                OrchestratorResponse,
                str(e),
                content_dutch="Content generation failed",
                content_english=None,
                agent_chain=agent_chain,
                quality_metrics={},
                generation_metrics={},
            )
