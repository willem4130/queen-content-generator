"""AI client service for managing OpenAI/Anthropic API interactions."""

import json
import re
import time
from typing import Any, Literal

import tiktoken
from anthropic import Anthropic
from anthropic import RateLimitError as AnthropicRateLimitError
from openai import AsyncOpenAI
from openai import RateLimitError as OpenAIRateLimitError
from pydantic import BaseModel

from ..core.config import settings


class TokenUsage(BaseModel):
    """Token usage tracking."""

    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    estimated_cost: float


class AIResponse(BaseModel):
    """Standardized AI response."""

    content: str
    model: str
    usage: TokenUsage
    latency: float


class AIClient:
    """Unified AI client supporting OpenRouter, OpenAI, and Anthropic."""

    def __init__(self):
        self.openai_client = None
        self.anthropic_client = None
        self.openrouter_client = None
        self.default_model = settings.default_ai_model
        self.use_openrouter = False

        # Priority: OpenRouter > Direct APIs
        if settings.openrouter_api_key and settings.openrouter_api_key != "sk-or-...":
            # OpenRouter uses OpenAI client with custom base URL
            self.openrouter_client = AsyncOpenAI(
                api_key=settings.openrouter_api_key,
                base_url="https://openrouter.ai/api/v1",
                default_headers={
                    "HTTP-Referer": "https://github.com/queencontentai",  # Optional
                    "X-Title": "Queen Content Agent",  # Optional
                },
            )
            self.use_openrouter = True
        elif settings.openai_api_key and settings.openai_api_key != "sk-...":
            self.openai_client = AsyncOpenAI(api_key=settings.openai_api_key)

        if settings.anthropic_api_key and settings.anthropic_api_key != "sk-ant-...":
            self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key)

    def count_tokens(self, text: str, model: str = "gpt-4") -> int:
        """Count tokens for a given text."""
        try:
            encoding = tiktoken.encoding_for_model(model)
        except KeyError:
            encoding = tiktoken.get_encoding("cl100k_base")
        return len(encoding.encode(text))

    def estimate_cost(
        self, prompt_tokens: int, completion_tokens: int, model: str
    ) -> float:
        """Estimate cost based on token usage."""
        # Remove provider prefix if present (e.g., "openai/gpt-4" -> "gpt-4")
        model_name = model.split("/")[-1] if "/" in model else model

        # Pricing as of 2024 (per 1M tokens)
        pricing = {
            # OpenAI models
            "gpt-4o": {"prompt": 2.50, "completion": 10.00},
            "gpt-4o-mini": {"prompt": 0.15, "completion": 0.60},
            "gpt-4-turbo": {"prompt": 10.00, "completion": 30.00},
            "gpt-3.5-turbo": {"prompt": 0.50, "completion": 1.50},
            # Anthropic models
            "claude-3-5-sonnet": {"prompt": 3.00, "completion": 15.00},
            "claude-3-5-sonnet-20241022": {"prompt": 3.00, "completion": 15.00},
            "claude-3-opus": {"prompt": 15.00, "completion": 75.00},
            "claude-3-haiku": {"prompt": 0.25, "completion": 1.25},
            # Meta models (via OpenRouter)
            "llama-3.1-70b-instruct": {"prompt": 0.70, "completion": 0.80},
            "llama-3.1-8b-instruct": {"prompt": 0.10, "completion": 0.10},
            # Google models (via OpenRouter)
            "gemini-pro": {"prompt": 0.50, "completion": 1.50},
            "gemini-pro-1.5": {"prompt": 1.25, "completion": 5.00},
        }

        # Default to GPT-4o-mini pricing if model not found
        model_pricing = pricing.get(model_name, pricing["gpt-4o-mini"])

        prompt_cost = (prompt_tokens / 1_000_000) * model_pricing["prompt"]
        completion_cost = (completion_tokens / 1_000_000) * model_pricing["completion"]

        return prompt_cost + completion_cost

    async def generate(
        self,
        prompt: str,
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 2000,
        system_prompt: str | None = None,
        response_format: Literal["text", "json"] = "text",
        retry_count: int = 3,
    ) -> AIResponse:
        """Generate content using AI."""
        model = model or self.default_model

        # Determine provider and client to use
        is_anthropic = "claude" in model.lower()

        # Retry logic for rate limits
        for attempt in range(retry_count):
            try:
                # Use OpenRouter if available (supports all models)
                if self.openrouter_client:
                    return await self._generate_openai(
                        prompt,
                        model,
                        temperature,
                        max_tokens,
                        system_prompt,
                        response_format,
                        client=self.openrouter_client,
                    )
                # Fall back to direct APIs
                if is_anthropic and self.anthropic_client:
                    return await self._generate_anthropic(
                        prompt, model, temperature, max_tokens, system_prompt
                    )
                if self.openai_client:
                    return await self._generate_openai(
                        prompt,
                        model,
                        temperature,
                        max_tokens,
                        system_prompt,
                        response_format,
                        client=self.openai_client,
                    )
                # Fallback to mock response if no API keys configured
                return self._generate_mock(prompt, model)

            except (OpenAIRateLimitError, AnthropicRateLimitError) as e:
                if attempt < retry_count - 1:
                    wait_time = 2**attempt  # Exponential backoff
                    time.sleep(wait_time)
                    continue
                raise e

        raise RuntimeError("Failed to generate content after retries")

    async def _generate_openai(
        self,
        prompt: str,
        model: str,
        temperature: float,
        max_tokens: int,
        system_prompt: str | None,
        response_format: Literal["text", "json"],
        client: AsyncOpenAI | None = None,
    ) -> AIResponse:
        """Generate using OpenAI or OpenRouter."""
        # Use provided client or default OpenAI client
        client = client or self.openai_client
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        kwargs = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        if response_format == "json":
            kwargs["response_format"] = {"type": "json_object"}

        start_time = time.time()
        response = await client.chat.completions.create(**kwargs)
        latency = time.time() - start_time

        # Parse response
        content = response.choices[0].message.content
        usage = TokenUsage(
            prompt_tokens=response.usage.prompt_tokens,
            completion_tokens=response.usage.completion_tokens,
            total_tokens=response.usage.total_tokens,
            estimated_cost=self.estimate_cost(
                response.usage.prompt_tokens,
                response.usage.completion_tokens,
                model,
            ),
        )

        return AIResponse(
            content=content,
            model=model,
            usage=usage,
            latency=latency,
        )

    async def _generate_anthropic(
        self,
        prompt: str,
        model: str,
        temperature: float,
        max_tokens: int,
        system_prompt: str | None,
    ) -> AIResponse:
        """Generate using Anthropic."""
        messages = [{"role": "user", "content": prompt}]

        start_time = time.time()
        response = self.anthropic_client.messages.create(
            model=model,
            messages=messages,
            system=system_prompt or "",
            temperature=temperature,
            max_tokens=max_tokens,
        )
        latency = time.time() - start_time

        # Calculate token usage
        prompt_tokens = self.count_tokens(prompt + (system_prompt or ""), model)
        completion_tokens = self.count_tokens(response.content[0].text, model)

        usage = TokenUsage(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
            estimated_cost=self.estimate_cost(prompt_tokens, completion_tokens, model),
        )

        return AIResponse(
            content=response.content[0].text,
            model=model,
            usage=usage,
            latency=latency,
        )

    def _generate_mock(self, prompt: str, model: str) -> AIResponse:
        """Generate mock response when no API keys are configured."""
        # Count tokens for mock response
        prompt_tokens = self.count_tokens(prompt, model)
        mock_content = (
            "This is a mock response. Please configure OPENAI_API_KEY or "
            "ANTHROPIC_API_KEY in your .env file to enable real AI generation."
        )
        completion_tokens = self.count_tokens(mock_content, model)

        return AIResponse(
            content=mock_content,
            model=model,
            usage=TokenUsage(
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=prompt_tokens + completion_tokens,
                estimated_cost=0.0,
            ),
            latency=0.1,
        )

    async def generate_json(
        self,
        prompt: str,
        model: str | None = None,
        temperature: float = 0.7,
        max_tokens: int = 2000,
        system_prompt: str | None = None,
        retry_count: int = 3,
    ) -> tuple[dict[str, Any], AIResponse]:
        """Generate JSON response from AI."""
        # Add JSON instruction to prompt
        json_prompt = f"{prompt}\n\nPlease respond with valid JSON only, no other text."

        response = await self.generate(
            prompt=json_prompt,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
            system_prompt=system_prompt,
            response_format="json",
            retry_count=retry_count,
        )

        try:
            parsed_json = json.loads(response.content)
            return parsed_json, response
        except json.JSONDecodeError:
            # Try to extract JSON from the response

            json_match = re.search(r"\{.*\}", response.content, re.DOTALL)
            if json_match:
                try:
                    parsed_json = json.loads(json_match.group())
                    return parsed_json, response
                except json.JSONDecodeError:
                    pass

            # Return error dict if parsing fails
            return {
                "error": "Failed to parse JSON response",
                "raw_content": response.content,
            }, response
