"""Test script to verify OpenRouter integration."""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.queen_content.core.config import settings
from src.queen_content.services.ai_client import AIClient


def check_api_keys():
    """Check which API keys are configured."""

    if settings.openrouter_api_key:
        settings.openrouter_api_key[:8] + "..." + settings.openrouter_api_key[-4:]
    else:
        pass

    if settings.openai_api_key:
        pass

    if settings.anthropic_api_key:
        pass

    return bool(settings.openrouter_api_key)


async def test_openrouter_connection():
    """Test basic connection to OpenRouter."""

    client = AIClient()

    # Check which client is active
    if client.openrouter_client or client.openai_client or client.anthropic_client:
        pass
    else:
        return False

    # Test with a simple prompt
    try:
        await client.generate(
            prompt="Say 'Hello from OpenRouter' in exactly 5 words.",
            model=settings.default_ai_model,
            max_tokens=50,
            temperature=0.1,
        )

        return True

    except Exception as e:
        if "401" in str(e) or "404" in str(e):
            pass

        return False


async def test_multiple_models():
    """Test different models available through OpenRouter."""

    client = AIClient()

    if not client.openrouter_client:
        return

    # Models to test
    models = [
        "openai/gpt-3.5-turbo",  # Cheapest OpenAI
        "openai/gpt-4o-mini",  # Balanced OpenAI
        "anthropic/claude-3-haiku",  # Cheapest Anthropic
        "meta-llama/llama-3.1-8b-instruct",  # Open source
    ]

    prompt = "Write a haiku about coding"

    for model in models:
        try:
            await client.generate(
                prompt=prompt, model=model, max_tokens=100, temperature=0.7
            )

        except Exception as e:
            error_msg = str(e)
            if "404" in error_msg or "not found" in error_msg.lower():
                pass
            else:
                pass


async def main():
    """Run all OpenRouter tests."""

    # Check API keys
    has_key = check_api_keys()

    if not has_key:
        return

    # Test connection
    success = await test_openrouter_connection()

    if success:
        # Test multiple models if connection works
        await test_multiple_models()


if __name__ == "__main__":
    asyncio.run(main())
