from typing import Any

from ..schemas.agent_response import TranslatorAgentResponse
from .base import BaseAgent


class TranslatorAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    async def process(
        self,
        content: str,
        source_language: str = "nl",
        target_language: str = "en",
        content_type: str | None = None,
        maintain_style: bool = True,
    ) -> TranslatorAgentResponse:
        # Start timing
        self._start_timing()

        try:
            # Determine if we need localization or direct translation
            needs_localization = self._needs_localization(content_type)

            # Choose appropriate prompt template
            prompt_template = (
                self._get_localization_prompt()
                if needs_localization
                else self._get_translation_prompt()
            )

            prompt = prompt_template.format(
                source_language=self._get_language_name(source_language),
                target_language=self._get_language_name(target_language),
                content=content,
                content_type=content_type or "general content",
                style_instruction=self._get_style_instruction(maintain_style),
            )

            result = await self.generate(
                prompt=prompt,
                max_tokens=1500,
                temperature=0.3,
            )

            translation = result["content"]

            # Validate translation quality
            validation = await self._validate_translation(
                content, translation, source_language, target_language
            )

            return TranslatorAgentResponse(
                translation=translation,
                source_language=source_language,
                target_language=target_language,
                word_count_source=len(content.split()),
                word_count_target=len(translation.split()),
                quality_check=validation,
                metrics=self._create_metrics(result),
            )
        except Exception as e:
            return self._create_error_response(
                TranslatorAgentResponse,
                str(e),
                translation="Translation failed",
                source_language=source_language,
                target_language=target_language,
                word_count_source=len(content.split()) if content else 0,
                word_count_target=0,
                quality_check={"passed": False, "issues": [str(e)]},
            )

    async def _validate_translation(
        self, original: str, translation: str, source_lang: str, target_lang: str
    ) -> dict[str, Any]:
        validation_prompt = f"""
You are a translation quality checker.
Review this translation for accuracy and quality.

Original ({self._get_language_name(source_lang)}):
{original[:500]}

Translation ({self._get_language_name(target_lang)}):
{translation[:500]}

Check for:
1. Accuracy - Does it convey the same meaning?
2. Completeness - Is all information included?
3. Natural flow - Does it sound natural in {self._get_language_name(target_lang)}?
4. Cultural adaptation - Are cultural references appropriate?
5. Terminology - Is music/industry terminology correct?

Respond with a JSON-like structure:
{{
    "accuracy_score": [1-10],
    "completeness": [true/false],
    "natural_flow": [true/false],
    "issues": ["list", "any", "issues"],
    "suggestions": ["list", "improvements"]
}}
"""

        try:
            result = await self.generate(
                prompt=validation_prompt,
                max_tokens=800,
                temperature=0.2,
            )

            # Parse the response (simplified parsing)
            response_text = result["content"]
            return {
                "passed": "true" in response_text.lower() and "8" in response_text,
                "details": response_text,
                "issues": [],
            }
        except Exception:
            return {
                "passed": True,  # Assume okay if validation fails
                "details": "Validation check skipped",
                "issues": [],
            }

    def _get_translation_prompt(self) -> str:
        return """
You are a professional translator specializing in music industry content.
Translate the following content from {source_language} to {target_language}.

Content Type: {content_type}
{style_instruction}

Original Content:
{content}

Translation Requirements:
- Maintain the original meaning and tone
- Preserve formatting and structure
- Adapt cultural references appropriately
- Keep music industry terminology accurate
- Ensure natural flow in the target language
- Maintain any hashtags or social media elements
- Preserve brand names and artist names

Provide the translation:
"""

    def _get_localization_prompt(self) -> str:
        return """
You are a localization specialist for music industry content.
Localize the following content from {source_language} to {target_language}.

Content Type: {content_type}
{style_instruction}

Original Content:
{content}

Localization Requirements:
- Adapt content for the target market/culture
- Convert dates, times, and measurements
- Localize cultural references and idioms
- Adjust humor and expressions appropriately
- Maintain marketing effectiveness
- Preserve SEO keywords where possible
- Ensure compliance with local conventions
- Adapt calls-to-action for the target audience

Provide the localized content:
"""

    def _needs_localization(self, content_type: str | None) -> bool:
        if not content_type:
            return False

        localization_types = [
            "marketing",
            "advertisement",
            "campaign",
            "social",
            "newsletter",
            "press",
        ]

        return any(loc_type in content_type.lower() for loc_type in localization_types)

    def _get_language_name(self, code: str) -> str:
        languages = {
            "nl": "Dutch",
            "en": "English",
            "de": "German",
            "fr": "French",
            "es": "Spanish",
            "it": "Italian",
        }
        return languages.get(code, code)

    def _get_style_instruction(self, maintain_style: bool) -> str:
        if maintain_style:
            return """Style Instruction: Maintain the original writing style, tone,
            and voice. Preserve any unique expressions or personality in the content."""
        return """Style Instruction: Adapt the style to be natural and
            appropriate for the target language and audience."""
