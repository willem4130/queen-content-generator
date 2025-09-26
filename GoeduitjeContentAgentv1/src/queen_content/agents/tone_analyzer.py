"""Tone analyzer agent for extracting tone of voice from content sources."""

import json
import logging
from typing import Any

import httpx
from bs4 import BeautifulSoup

from .base import BaseAgent

logger = logging.getLogger(__name__)


class ToneAnalyzerAgent(BaseAgent):
    """Agent for analyzing content sources to derive tone of voice."""

    def __init__(self, model: str | None = None, **kwargs):
        super().__init__(model=model or "openai/gpt-4o", **kwargs)

    async def analyze_url(self, url: str) -> dict[str, Any]:
        """Scrape and analyze content from a URL."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=30.0)
                response.raise_for_status()

                # Parse HTML content
                soup = BeautifulSoup(response.text, "html.parser")

                # Extract text content
                text_content = soup.get_text(separator=" ", strip=True)

                # Limit text to reasonable size for analysis
                text_content = text_content[:5000]

                return await self.analyze_text(text_content, source=url)
        except Exception as e:
            logger.error(f"Error analyzing URL {url}: {e}")
            return {"error": str(e)}

    async def analyze_text(
        self, text: str, source: str = "direct_input"
    ) -> dict[str, Any]:
        """Analyze text content to extract tone characteristics."""

        system_prompt = """You are an expert content analyst specializing in tone of voice analysis.
        Analyze the provided text and extract detailed tone of voice characteristics.
        Return your analysis as a structured JSON object."""

        prompt = f"""Analyze the following text and extract its tone of voice characteristics:

        Text: {text[:3000]}

        Provide a comprehensive JSON analysis with the following structure:
        {{
            "formality_level": "formal/semi-formal/casual",
            "energy_level": "high/medium/low",
            "writing_style": "descriptive/concise/narrative/technical",
            "personality_traits": ["trait1", "trait2", "trait3"],
            "vocabulary_complexity": "simple/moderate/complex",
            "sentence_structure": "short/varied/complex",
            "emotional_tone": "positive/neutral/serious/playful",
            "target_audience": "description of apparent target audience",
            "unique_characteristics": ["characteristic1", "characteristic2"],
            "key_phrases": ["phrase1", "phrase2", "phrase3"],
            "do_guidelines": ["guideline1", "guideline2"],
            "dont_guidelines": ["guideline1", "guideline2"],
            "brand_voice_summary": "A brief summary of the overall brand voice"
        }}"""

        json_data, metadata = await self.generate_json(
            prompt=prompt, system_prompt=system_prompt, max_tokens=1500
        )

        return {"source": source, "analysis": json_data, "metadata": metadata}

    async def analyze_multiple_sources(self, sources: list[dict]) -> dict[str, Any]:
        """Analyze multiple sources and synthesize a unified tone profile."""

        all_analyses = []

        for source in sources:
            if source["type"] == "url":
                analysis = await self.analyze_url(source["content"])
            elif source["type"] == "text":
                analysis = await self.analyze_text(
                    source["content"], source.get("name", "text")
                )
            else:
                continue

            if "error" not in analysis:
                all_analyses.append(analysis)

        if not all_analyses:
            return {"error": "No valid sources could be analyzed"}

        # Synthesize all analyses into a unified tone profile
        return await self.synthesize_tone_profile(all_analyses)

    async def synthesize_tone_profile(self, analyses: list[dict]) -> dict[str, Any]:
        """Synthesize multiple analyses into a unified tone profile."""

        system_prompt = """You are an expert at synthesizing multiple tone analyses into a cohesive profile.
        Create a unified tone of voice profile that captures the essence of all provided analyses."""

        analyses_text = json.dumps(analyses, indent=2)

        prompt = f"""Based on these individual tone analyses, create a unified tone of voice profile:

        Analyses:
        {analyses_text[:4000]}

        Create a comprehensive unified tone profile with this structure:
        {{
            "name": "Suggested name for this tone",
            "description": "Overall description of the unified tone",
            "formality_level": "formal/semi-formal/casual",
            "energy_level": "high/medium/low",
            "personality_traits": ["top 5 traits"],
            "vocabulary_style": "description of vocabulary usage",
            "sentence_structure": "description of sentence patterns",
            "key_characteristics": ["key characteristic 1", "characteristic 2"],
            "do_guidelines": ["top 5 things to do"],
            "dont_guidelines": ["top 5 things to avoid"],
            "example_phrases": ["example 1", "example 2", "example 3"],
            "prompt_template": "A template for AI to replicate this tone: Write in a ... voice that ...",
            "consistency_notes": "Notes on maintaining consistency across content"
        }}"""

        json_data, metadata = await self.generate_json(
            prompt=prompt, system_prompt=system_prompt, max_tokens=2000
        )

        return {
            "unified_profile": json_data,
            "source_count": len(analyses),
            "metadata": metadata,
        }

    async def compare_tones(self, tone1: dict, tone2: dict) -> dict[str, Any]:
        """Compare two tone profiles and identify differences."""

        system_prompt = """You are an expert at comparing tone of voice profiles.
        Identify key similarities and differences between two tone profiles."""

        prompt = f"""Compare these two tone of voice profiles:

        Tone 1: {json.dumps(tone1, indent=2)[:2000]}

        Tone 2: {json.dumps(tone2, indent=2)[:2000]}

        Provide a detailed comparison with this structure:
        {{
            "similarity_score": 0-100,
            "key_similarities": ["similarity 1", "similarity 2"],
            "key_differences": ["difference 1", "difference 2"],
            "formality_comparison": "description",
            "energy_comparison": "description",
            "personality_comparison": "description",
            "recommendation": "Which tone is more suitable for what purposes"
        }}"""

        json_data, metadata = await self.generate_json(
            prompt=prompt, system_prompt=system_prompt, max_tokens=1000
        )

        return {"comparison": json_data, "metadata": metadata}

    async def generate_tone_examples(
        self, tone_profile: dict, content_type: str = "social_post"
    ) -> dict[str, Any]:
        """Generate example content in the specified tone."""

        system_prompt = f"""You are a content writer who can perfectly replicate any tone of voice.
        Use the provided tone profile to generate example {content_type} content."""

        prompt = f"""Using this tone profile, generate 3 example {content_type}s:

        Tone Profile: {json.dumps(tone_profile, indent=2)[:2000]}

        Generate diverse examples that showcase the tone with this structure:
        {{
            "examples": [
                {{
                    "title": "Example 1 title/topic",
                    "content": "The actual content text",
                    "tone_elements_used": ["element1", "element2"]
                }},
                {{
                    "title": "Example 2 title/topic",
                    "content": "The actual content text",
                    "tone_elements_used": ["element1", "element2"]
                }},
                {{
                    "title": "Example 3 title/topic",
                    "content": "The actual content text",
                    "tone_elements_used": ["element1", "element2"]
                }}
            ],
            "tone_consistency_notes": "Notes on maintaining this tone"
        }}"""

        json_data, metadata = await self.generate_json(
            prompt=prompt, system_prompt=system_prompt, max_tokens=2000
        )

        return {
            "content_type": content_type,
            "generated_examples": json_data,
            "metadata": metadata,
        }

    async def process(self, **kwargs) -> dict[str, Any]:
        """Main processing method for tone analysis tasks."""

        task = kwargs.get("task", "analyze")

        if task == "analyze_url":
            url = kwargs.get("url")
            return await self.analyze_url(url)

        if task == "analyze_text":
            text = kwargs.get("text")
            return await self.analyze_text(text)

        if task == "analyze_multiple":
            sources = kwargs.get("sources", [])
            return await self.analyze_multiple_sources(sources)

        if task == "compare":
            tone1 = kwargs.get("tone1")
            tone2 = kwargs.get("tone2")
            return await self.compare_tones(tone1, tone2)

        if task == "generate_examples":
            tone_profile = kwargs.get("tone_profile")
            content_type = kwargs.get("content_type", "social_post")
            return await self.generate_tone_examples(tone_profile, content_type)

        return {"error": f"Unknown task: {task}"}
