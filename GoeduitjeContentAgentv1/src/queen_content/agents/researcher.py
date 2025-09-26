import logging
from typing import Any

import httpx
from bs4 import BeautifulSoup

from ..core.config import settings
from ..schemas.agent_response import ResearchAgentResponse
from .base import BaseAgent

logger = logging.getLogger(__name__)


class ResearchAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.http_client = httpx.AsyncClient(
            headers={"User-Agent": settings.user_agent},
            timeout=settings.scraping_timeout,
        )

    async def process(
        self,
        band_id: int,
        topic: str,
        context: dict[str, Any],
    ) -> ResearchAgentResponse:
        band_name = context.get("band_name", "")
        band_genre = context.get("band_genre", "")
        band_bio = context.get("band_bio", "")

        # Gather research data
        web_research = await self._search_web(band_name, topic)

        # Create research summary prompt
        research_prompt_template = """
            You are a research assistant for Dutch bands and musicians.

            Band Information:
            Name: {band_name}
            Genre: {band_genre}
            Biography: {band_bio}

            Research Topic: {topic}

            Web Research Data:
            {web_data}

            Please create a comprehensive research summary that includes:
            1. Key facts and information about the band
            2. Relevant context for the topic
            3. Current trends in the Dutch music scene
            4. Target audience insights
            5. Marketing opportunities

            Focus on information that will be useful for content creation.
            Provide specific, actionable insights.
            """

        # Start timing
        self._start_timing()

        # Generate research summary using the AI client
        try:
            result = await self.generate(
                prompt=research_prompt_template.format(
                    band_name=band_name,
                    band_genre=band_genre,
                    band_bio=band_bio,
                    topic=topic,
                    web_data=web_research,
                )
            )

            summary_content = result["content"]
            return ResearchAgentResponse(
                summary=summary_content,
                sources=web_research.get("sources", []),
                key_insights=self._extract_key_insights(summary_content),
                metrics=self._create_metrics(result),
            )
        except Exception as e:
            return self._create_error_response(
                ResearchAgentResponse,
                str(e),
                summary="Research gathering failed",
                sources=[],
                key_insights=[],
            )

    async def _search_web(self, band_name: str, topic: str) -> dict[str, Any]:
        sources = []
        content = []

        # Search for band information
        search_queries = [
            f"{band_name} Dutch band {topic}",
            f"{band_name} Netherlands music",
            f"Dutch music scene {topic}",
        ]

        for query in search_queries[:2]:  # Limit to avoid rate limiting
            try:
                # Using DuckDuckGo HTML version for simplicity
                search_url = f"https://html.duckduckgo.com/html/?q={query}"
                response = await self.http_client.get(search_url)

                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, "html.parser")

                    # Extract search results
                    results = soup.find_all("div", class_="result__body", limit=3)
                    for result in results:
                        title = result.find("h2", class_="result__title")
                        snippet = result.find("a", class_="result__snippet")

                        if title and snippet:
                            content.append(f"{title.text}: {snippet.text}")
                            sources.append(query)

            except Exception as e:
                logger.warning(f"Failed to fetch web data for query '{query}': {e}")
                continue

        return {
            "content": "\n".join(content) if content else "No web data found",
            "sources": sources,
        }

    def _extract_key_insights(self, summary: str) -> list[str]:
        # Simple extraction of key points
        insights = []
        lines = summary.split("\n")

        for raw_line in lines:
            line = raw_line.strip()
            if line and (
                line.startswith(("•", "-", "*", "1.", "2.", "3."))
                or "important" in line.lower()
                or "key" in line.lower()
                or "trend" in line.lower()
            ):
                cleaned = line.lstrip("•-*1234567890. ")
                if cleaned:
                    insights.append(cleaned[:200])  # Limit length

        return insights[:5]  # Return top 5 insights

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.http_client.aclose()
