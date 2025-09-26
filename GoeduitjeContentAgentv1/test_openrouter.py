#!/usr/bin/env python3
"""Test OpenRouter integration."""

import asyncio
import os
import traceback

from dotenv import load_dotenv
from src.queen_content.services.ai_client import AIClient


async def test_openrouter():
    """Test OpenRouter through AIClient."""
    # Unset shell env var if exists
    if "OPENROUTER_API_KEY" in os.environ:
        del os.environ["OPENROUTER_API_KEY"]

    # Load from .env
    load_dotenv(override=True)

    client = AIClient()

    try:
        await client.generate(
            prompt="Say 'Hello, OpenRouter is working!' in exactly those words.",
            model="openai/gpt-4o-mini",
            temperature=0,
            max_tokens=20,
        )

    except Exception:
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(test_openrouter())
