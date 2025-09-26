from typing import Any

from ..schemas.agent_response import QualityAgentResponse
from .base import BaseAgent


class QualityAgent(BaseAgent):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    async def process(
        self,
        content_dutch: str,
        content_english: str | None,
        category: str,
        parameters: dict[str, Any],
    ) -> QualityAgentResponse:
        # Start timing
        self._start_timing()

        try:
            # Perform quality check on Dutch content
            dutch_quality = await self._check_quality(
                content_dutch, "Dutch", category, parameters
            )

            # Perform quality check on English content if provided
            english_quality = None
            if content_english:
                english_quality = await self._check_quality(
                    content_english, "English", category, parameters
                )

            # Refine content if quality score is below threshold
            refined_dutch = content_dutch
            refined_english = content_english

            if dutch_quality["score"] < 7:
                refined_dutch = await self._refine_content(
                    content_dutch, dutch_quality["issues"], "Dutch"
                )

            if english_quality and english_quality["score"] < 7:
                refined_english = await self._refine_content(
                    content_english, english_quality["issues"], "English"
                )

            # Calculate overall quality score
            overall_score = self._calculate_overall_score(
                dutch_quality, english_quality
            )

            # Calculate improvements made
            improvements_made = refined_dutch != content_dutch or (
                refined_english and refined_english != content_english
            )

            # Create metrics for token calculation
            token_estimate = len((refined_dutch + (refined_english or "")).split()) * 2
            mock_generation_result = {
                "tokens": token_estimate,
                "cost": token_estimate * 0.00001,  # Rough estimate
                "model": self.model_name,
            }

            return QualityAgentResponse(
                quality_score=overall_score,
                refined_content_dutch=refined_dutch,
                refined_content_english=refined_english,
                quality_metrics={
                    "dutch_quality": dutch_quality,
                    "english_quality": english_quality,
                },
                improvements_made=improvements_made,
                metrics=self._create_metrics(mock_generation_result),
            )
        except Exception as e:
            return self._create_error_response(
                QualityAgentResponse,
                str(e),
                quality_score=5,
                refined_content_dutch="Quality check failed",
                refined_content_english=None,
                quality_metrics={},
                improvements_made=False,
            )

    async def _check_quality(
        self, content: str, language: str, category: str, parameters: dict[str, Any]
    ) -> dict[str, Any]:
        keywords = parameters.get("keywords", [])
        target_audience = parameters.get("target_audience", "general music fans")

        prompt = self._get_quality_check_prompt().format(
            content=content,
            language=language,
            category=category,
            keywords=", ".join(keywords) if keywords else "none",
            target_audience=target_audience,
        )

        try:
            result = await self.generate(
                prompt=prompt,
                max_tokens=1000,
                temperature=0.3,
            )

            # Parse the quality assessment
            return self._parse_quality_assessment(result["content"])

        except Exception as e:
            return {
                "score": 5,
                "issues": [f"Quality check failed: {str(e)}"],
                "strengths": [],
                "suggestions": [],
            }

    async def _refine_content(
        self, content: str, issues: list[str], language: str
    ) -> str:
        if not issues:
            return content

        prompt = self._get_refinement_prompt().format(
            content=content,
            language=language,
            issues="\n".join(f"- {issue}" for issue in issues[:5]),  # Limit issues
        )

        try:
            result = await self.generate(
                prompt=prompt,
                max_tokens=1500,
                temperature=0.5,
            )

            return result["content"]
        except Exception:
            # Return original content if refinement fails
            return content

    def _parse_quality_assessment(self, assessment_text: str) -> dict[str, Any]:
        # Simple parsing logic - in production, use proper JSON parsing
        score = 5  # Default score
        issues = []
        strengths = []
        suggestions = []

        lines = assessment_text.split("\n")
        current_section = None

        for raw_line in lines:
            line = raw_line.strip()
            if not line:
                continue

            # Look for score
            if "score" in line.lower() and any(char.isdigit() for char in line):
                try:
                    score = int("".join(char for char in line if char.isdigit()))
                    score = min(10, max(1, score))  # Clamp between 1-10
                except ValueError:
                    pass

            # Identify sections
            if "issue" in line.lower() or "problem" in line.lower():
                current_section = "issues"
            elif "strength" in line.lower() or "good" in line.lower():
                current_section = "strengths"
            elif "suggestion" in line.lower() or "improve" in line.lower():
                current_section = "suggestions"
            elif line.startswith(("-", "*", "•", "1.", "2.", "3.")):
                # Add to current section
                cleaned = line.lstrip("-*•1234567890. ")
                if cleaned:
                    if current_section == "issues":
                        issues.append(cleaned)
                    elif current_section == "strengths":
                        strengths.append(cleaned)
                    elif current_section == "suggestions":
                        suggestions.append(cleaned)

        return {
            "score": score,
            "issues": issues[:5],  # Limit to top 5
            "strengths": strengths[:5],
            "suggestions": suggestions[:5],
        }

    def _calculate_overall_score(
        self, dutch_quality: dict[str, Any], english_quality: dict[str, Any] | None
    ) -> int:
        if english_quality:
            # Average of both scores, with Dutch weighted slightly higher
            return round(
                (dutch_quality["score"] * 0.6) + (english_quality["score"] * 0.4)
            )
        return dutch_quality["score"]

    def _get_quality_check_prompt(self) -> str:
        return """
You are a content quality assessor specializing in music industry content.
Evaluate the following {language} content for quality and effectiveness.

Content Category: {category}
Target Audience: {target_audience}
Required Keywords: {keywords}

Content to Evaluate:
{content}

Assess the content based on:
1. Grammar and Spelling - Is it error-free?
2. Clarity and Readability - Is it easy to understand?
3. Engagement - Will it capture the audience's attention?
4. SEO Optimization - Are keywords naturally integrated?
5. Brand Voice - Is it consistent and appropriate?
6. Call-to-Action - Is there a clear next step?
7. Cultural Appropriateness - Is it suitable for the target market?
8. Completeness - Does it cover the topic adequately?
9. Originality - Is it unique and interesting?
10. Technical Accuracy - Are facts and details correct?

Provide your assessment with:
- Overall Score (1-10)
- Issues found (list main problems)
- Strengths (what works well)
- Suggestions for improvement

Format your response clearly with labeled sections.
"""

    def _get_refinement_prompt(self) -> str:
        return """
You are a content editor specializing in music industry content.
Refine the following {language} content to address these issues:

Issues to Fix:
{issues}

Original Content:
{content}

Requirements for refinement:
- Fix all identified issues
- Maintain the original message and intent
- Preserve the overall structure
- Keep the same tone and style
- Ensure natural flow
- Maintain or improve SEO value
- Keep approximately the same length

Provide the refined content:
"""
