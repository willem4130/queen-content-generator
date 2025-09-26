import time

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from ..agents.orchestrator import ContentOrchestrator
from ..models.band import Band
from ..models.content import GeneratedContent
from ..models.template import PostCategory
from ..schemas.content import ContentGenerate


class ContentService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.orchestrator = None

    def _get_orchestrator(self) -> ContentOrchestrator:
        if not self.orchestrator:
            self.orchestrator = ContentOrchestrator()
        return self.orchestrator

    async def get(self, content_id: int) -> GeneratedContent | None:
        result = await self.db.execute(
            select(GeneratedContent).where(GeneratedContent.id == content_id)
        )
        return result.scalar_one_or_none()

    async def get_by_band(
        self, band_id: int, skip: int = 0, limit: int = 100
    ) -> list[GeneratedContent]:
        result = await self.db.execute(
            select(GeneratedContent)
            .where(GeneratedContent.band_id == band_id)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def generate_content(
        self, content_request: ContentGenerate
    ) -> GeneratedContent:
        start_time = time.time()

        # Get band information
        band_result = await self.db.execute(
            select(Band)
            .options(selectinload(Band.websites))
            .where(Band.id == content_request.band_id)
        )
        band = band_result.scalar_one_or_none()

        if not band:
            raise ValueError(f"Band with ID {content_request.band_id} not found")

        # Get category information
        category_result = await self.db.execute(
            select(PostCategory).where(PostCategory.id == content_request.category_id)
        )
        category = category_result.scalar_one_or_none()

        if not category:
            raise ValueError(
                f"Category with ID {content_request.category_id} not found"
            )

        # Prepare context for agents
        context = {
            "band_name": band.name,
            "band_genre": band.tribute_to or "Dutch music",
            "band_bio": band.bio or "",
            "tone_of_voice": band.analyzed_tone or {"style": "professional"},
            "websites": [
                {"type": site.website_type, "url": site.url} for site in band.websites
            ]
            if band.websites
            else [],
        }

        # Prepare parameters with defaults
        parameters = content_request.parameters or {}
        parameters.setdefault("word_count", 500)
        parameters.setdefault("style", "engaging")
        parameters.setdefault("keywords", [])
        parameters.setdefault("target_audience", "music fans")
        parameters["include_english"] = content_request.language == "both"

        try:
            # Use the orchestrator to generate content
            orchestrator = self._get_orchestrator()
            result = await orchestrator.process(
                band_id=content_request.band_id,
                category=category.name,
                topic=content_request.topic,
                context=context,
                parameters=parameters,
            )

            # Calculate generation time
            generation_time = time.time() - start_time

            # Create the content record
            content = GeneratedContent(
                band_id=content_request.band_id,
                category_id=content_request.category_id,
                topic=content_request.topic,
                content_dutch=result.content_dutch,
                content_english=result.content_english,
                parameters_used=parameters,
                agent_chain=result.agent_chain,
                generation_metrics={
                    "time": generation_time,
                    "tokens": result.generation_metrics.get("tokens_used", 0),
                    "model": result.generation_metrics.get("model", ""),
                    "quality_score": result.quality_metrics.get(
                        "dutch_quality", {}
                    ).get("score", 0),
                },
                status="completed",
            )

        except Exception as e:
            # If generation fails, create an error record
            content = GeneratedContent(
                band_id=content_request.band_id,
                category_id=content_request.category_id,
                topic=content_request.topic,
                content_dutch=f"Generation failed: {str(e)}",
                content_english=None,
                parameters_used=parameters,
                agent_chain=[{"agent": "Error", "status": "failed", "error": str(e)}],
                generation_metrics={
                    "time": time.time() - start_time,
                    "tokens": 0,
                    "error": str(e),
                },
                status="failed",
            )

        self.db.add(content)
        await self.db.commit()
        await self.db.refresh(content)

        return content

    async def add_feedback(self, content_id: int, feedback: str) -> bool:
        content = await self.get(content_id)
        if not content:
            return False

        content.feedback = feedback
        await self.db.commit()
        return True

    async def delete(self, content_id: int) -> bool:
        content = await self.get(content_id)
        if not content:
            return False

        await self.db.delete(content)
        await self.db.commit()
        return True
