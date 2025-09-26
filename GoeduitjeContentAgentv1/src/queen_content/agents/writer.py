"""Writer agent for creating social media content."""

from typing import Any

from ..schemas.agent_response import WriterAgentResponse
from .base import BaseAgent


class WriterAgent(BaseAgent):
    """Agent specialized in writing engaging social media content for bands."""

    async def process(
        self,
        category: str,
        topic: str,
        research_data: dict[str, Any],
        parameters: dict[str, Any],
        tone_of_voice: dict[str, Any] | None = None,
    ) -> WriterAgentResponse:
        """Generate content based on research and parameters."""
        # Start timing
        self._start_timing()

        try:
            # Get the appropriate system prompt
            system_prompt = self._get_system_prompt(category, tone_of_voice)

            # Create the user prompt
            user_prompt = self._create_user_prompt(
                category=category,
                topic=topic,
                research_data=research_data,
                parameters=parameters,
            )

            # Generate content using AI
            result = await self.generate(
                prompt=user_prompt,
                system_prompt=system_prompt,
                max_tokens=parameters.get("max_tokens", 2000),
            )

            content = result["content"]
            return WriterAgentResponse(
                content=content,
                category=category,
                word_count=len(content.split()),
                metrics=self._create_metrics(result),
            )
        except Exception as e:
            return self._create_error_response(
                WriterAgentResponse,
                str(e),
                content="Content generation failed",
                category=category,
                word_count=0,
            )

    def _get_system_prompt(self, category: str, tone_of_voice: dict | None) -> str:
        """Get system prompt based on category and tone."""
        tone_style = (
            tone_of_voice.get("style", "professional")
            if tone_of_voice
            else "professional"
        )
        tone_personality = (
            tone_of_voice.get("personality", "friendly")
            if tone_of_voice
            else "friendly"
        )

        base_prompt = f"""You are a professional social media content writer specializing in creating engaging posts for Dutch tribute bands.
Your writing style is {tone_style} with a {tone_personality} personality.
You write in Dutch unless specifically asked otherwise.
You understand music culture and can create authentic, engaging content that resonates with music fans.
You know how to craft posts that drive engagement and build community."""

        # Category-specific instructions
        category_prompts = {
            "blog": "Focus on creating informative, SEO-optimized blog articles with clear structure and engaging storytelling.",
            "social": "Create platform-specific social media posts with hooks, hashtags, and calls-to-action.",
            "newsletter": "Write personal, exclusive newsletter content that builds connection with subscribers.",
            "press": "Compose professional press releases following journalistic standards and conventions.",
            "bio": "Craft compelling artist biographies that capture the essence and journey of the band.",
            "tour_announcement": "Build excitement for upcoming shows with venue details and ticket information.",
            "behind_the_scenes": "Share intimate moments and stories that give fans exclusive access.",
            "member_spotlight": "Highlight individual band members, their talents, and personality.",
            "fan_engagement": "Create interactive posts that encourage participation and build community.",
            "new_music": "Announce and promote new covers, recordings, or performances.",
            "throwback": "Share nostalgic content about past performances or band milestones.",
        }

        category_key = self._map_category_key(category)
        if category_key in category_prompts:
            base_prompt += f"\n\nSpecialized focus: {category_prompts[category_key]}"

        return base_prompt

    def _map_category_key(self, category: str) -> str:
        """Map category to a key for prompts."""
        category_lower = category.lower()

        # Category mapping - keywords to category keys
        category_mappings = {
            "blog": ["blog", "artikel"],
            "social": ["social", "media"],
            "newsletter": ["newsletter", "nieuwsbrief"],
            "press": ["press", "pers"],
            "bio": ["bio", "biografie"],
            "tour_announcement": ["tour", "announcement"],
            "behind_the_scenes": ["behind", "scenes"],
            "member_spotlight": ["member", "spotlight"],
            "fan_engagement": ["fan", "engagement"],
            "new_music": ["music", "release"],
            "throwback": ["throwback", "nostalgia"],
        }

        # Find matching category
        for category_key, keywords in category_mappings.items():
            if any(keyword in category_lower for keyword in keywords):
                return category_key

        return category

    def _create_user_prompt(
        self,
        category: str,
        topic: str,
        research_data: dict[str, Any],
        parameters: dict[str, Any],
    ) -> str:
        """Create the user prompt for content generation."""
        # Extract parameters
        word_count = parameters.get("word_count", 500)
        style = parameters.get("style", "engaging")
        keywords = parameters.get("keywords", [])
        target_audience = parameters.get("target_audience", "music fans")

        # Get category-specific template
        category_key = self._map_category_key(category)

        if category_key == "social":
            return self._create_social_prompt(
                topic, research_data, word_count, style, keywords, target_audience
            )
        if category_key == "blog":
            return self._create_blog_prompt(
                topic, research_data, word_count, style, keywords, target_audience
            )
        if category_key == "newsletter":
            return self._create_newsletter_prompt(
                topic, research_data, word_count, style, keywords, target_audience
            )
        if category_key == "press":
            return self._create_press_prompt(
                topic, research_data, word_count, style, keywords, target_audience
            )
        if category_key == "bio":
            return self._create_bio_prompt(
                topic, research_data, word_count, style, keywords, target_audience
            )
        return self._create_default_prompt(
            category, topic, research_data, word_count, style, keywords, target_audience
        )

    def _create_social_prompt(
        self,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create prompt for social media content."""
        prompt = f"""Create social media posts in DUTCH about: {topic}

Context from research:
{research_data.get("summary", "No additional research available")}

Key insights to include:
{self._format_insights(research_data.get("key_insights", []))}

Requirements:
- Target audience: {target_audience}
- Style: {style}
- Maximum characters: {word_count}

Create the following posts:
1. Facebook post (engaging, 200-300 characters, personal tone)
2. Instagram caption (visual focus, 150-200 characters, include 8-10 hashtags)
3. Twitter/X post (concise, max 280 characters, 3-5 hashtags)

For each post include:
- Attention-grabbing opening
- Clear message
- Call-to-action
- Platform-appropriate hashtags
- Emojis for engagement (2-4 per post)

"""
        if keywords:
            prompt += f"Include these keywords naturally: {', '.join(keywords)}\n"

        prompt += "\nGenerate the social media posts now:"
        return prompt

    def _create_blog_prompt(
        self,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create prompt for blog content."""
        prompt = f"""Write a blog article in DUTCH about: {topic}

Background information:
{research_data.get("summary", "No additional research available")}

Key points to cover:
{self._format_insights(research_data.get("key_insights", []))}

Article requirements:
- Target audience: {target_audience}
- Writing style: {style}
- Word count: {word_count} words
- SEO-optimized

Structure:
1. Compelling headline (60-70 characters)
2. Meta description (150-160 characters)
3. Introduction (hook the reader)
4. Main body (3-5 sections with subheadings)
5. Conclusion with call-to-action
6. 5-7 relevant hashtags

"""
        if keywords:
            prompt += f"SEO keywords to include naturally: {', '.join(keywords)}\n"

        prompt += "\nWrite the complete blog article now:"
        return prompt

    def _create_newsletter_prompt(
        self,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create prompt for newsletter content."""
        prompt = f"""Create newsletter content in DUTCH about: {topic}

Context and updates:
{research_data.get("summary", "No additional context available")}

Important information:
{self._format_insights(research_data.get("key_insights", []))}

Newsletter requirements:
- Audience: {target_audience}
- Tone: {style}, personal and exclusive
- Length: {word_count} words

Include:
1. Subject line (40-50 characters, creates urgency)
2. Preview text (90-100 characters)
3. Personal greeting
4. Main story/update
5. Exclusive content or behind-the-scenes info
6. Upcoming events/releases
7. Personal closing message
8. Clear call-to-action buttons

"""
        if keywords:
            prompt += f"Topics to mention: {', '.join(keywords)}\n"

        prompt += "\nWrite the newsletter content now:"
        return prompt

    def _create_press_prompt(
        self,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create prompt for press release."""
        prompt = f"""Write a press release in DUTCH about: {topic}

Background information:
{research_data.get("summary", "No additional information available")}

Key messages:
{self._format_insights(research_data.get("key_insights", []))}

Press release requirements:
- Target media: {target_audience}
- Tone: {style}, professional
- Length: {word_count} words

Structure:
1. FOR IMMEDIATE RELEASE
2. Headline (compelling, newsworthy)
3. Subheadline (additional context)
4. Location, Date
5. Lead paragraph (who, what, when, where, why)
6. Body paragraphs (details, context)
7. Quote from band member/management
8. Boilerplate (band background)
9. Contact information
10. ### (end marker)

"""
        if keywords:
            prompt += f"Key terms to include: {', '.join(keywords)}\n"

        prompt += "\nWrite the press release now:"
        return prompt

    def _create_bio_prompt(
        self,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create prompt for artist biography."""
        prompt = f"""Write an artist biography in DUTCH focused on: {topic}

Background information:
{research_data.get("summary", "No additional information available")}

Highlights to include:
{self._format_insights(research_data.get("key_insights", []))}

Biography requirements:
- Audience: {target_audience}
- Tone: {style}
- Length: {word_count} words

Structure:
1. Compelling opening statement
2. Origins and formation
3. Musical journey and evolution
4. Key achievements and milestones
5. Musical style and influences
6. Current projects and releases
7. Future vision and goals
8. Closing statement

Make it narrative and engaging, not just a list of facts.

"""
        if keywords:
            prompt += f"Important elements to mention: {', '.join(keywords)}\n"

        prompt += "\nWrite the biography now:"
        return prompt

    def _create_default_prompt(
        self,
        category: str,
        topic: str,
        research_data: dict,
        word_count: int,
        style: str,
        keywords: list,
        target_audience: str,
    ) -> str:
        """Create default prompt for any category."""
        prompt = f"""Create {category} content in DUTCH about: {topic}

Context:
{research_data.get("summary", "No additional context available")}

Key information:
{self._format_insights(research_data.get("key_insights", []))}

Requirements:
- Target audience: {target_audience}
- Writing style: {style}
- Approximate length: {word_count} words
- Format appropriately for {category}

Create engaging, relevant content that:
- Captures attention immediately
- Delivers value to the audience
- Encourages engagement/action
- Maintains consistent tone throughout

"""
        if keywords:
            prompt += f"Include these keywords naturally: {', '.join(keywords)}\n"

        prompt += f"\nGenerate the {category} content now:"
        return prompt

    def _format_insights(self, insights: list) -> str:
        """Format insights for inclusion in prompts."""
        if not insights:
            return "- No specific insights available"
        return "\n".join(
            [f"- {insight}" for insight in insights[:5]]
        )  # Limit to 5 insights
