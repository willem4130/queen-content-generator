"""Test AI client fallback behavior."""

import asyncio
import os
import sys
from importlib import reload
from pathlib import Path

import src.queen_content.core.config as config_module

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.queen_content.core.config import settings
from src.queen_content.services.ai_client import AIClient


async def test_with_openrouter():
    """Test with OpenRouter configured."""

    if settings.openrouter_api_key:
        pass
    else:
        pass

    client = AIClient()

    if client.openrouter_client or client.openai_client or client.anthropic_client:
        pass
    else:
        pass

    try:
        await client.generate(
            prompt="Say 'Hello' in exactly one word", max_tokens=10, temperature=0.1
        )
        return True
    except Exception:
        return False


async def test_without_openrouter():
    """Test fallback when OpenRouter is not configured."""

    # Temporarily remove OpenRouter key
    original_key = os.environ.get("OPENROUTER_API_KEY", "")
    os.environ["OPENROUTER_API_KEY"] = ""

    # Reload settings
    reload(config_module)

    # Create new client without OpenRouter
    client = AIClient()

    if client.openrouter_client or client.openai_client or client.anthropic_client:
        pass
    else:
        pass

    try:
        await client.generate(
            prompt="Say 'Fallback' in exactly one word",
            model="gpt-3.5-turbo",  # Use OpenAI model directly
            max_tokens=10,
            temperature=0.1,
        )
        success = True
    except Exception:
        success = False

    # Restore original key
    if original_key:
        os.environ["OPENROUTER_API_KEY"] = original_key

    return success


async def test_model_routing():
    """Test different model routing."""

    client = AIClient()

    models_to_test = [
        ("openai/gpt-3.5-turbo", "OpenAI via OpenRouter"),
        ("anthropic/claude-3-haiku", "Anthropic via OpenRouter"),
        ("gpt-3.5-turbo", "Direct OpenAI format"),
    ]

    for model, _description in models_to_test:
        try:
            await client.generate(
                prompt="Reply with 'OK' only", model=model, max_tokens=10, temperature=0
            )
        except Exception as e:
            error_str = str(e)
            if "401" in error_str or "404" in error_str:
                pass
            else:
                pass


async def main():
    """Run all fallback tests."""

    # Check current configuration
    if settings.openrouter_api_key:
        pass
    else:
        pass

    if settings.openai_api_key:
        pass
    else:
        pass

    if settings.anthropic_api_key:
        pass
    else:
        pass

    # Run tests
    tests_passed = 0
    tests_total = 0

    # Test 1: With OpenRouter
    tests_total += 1
    if await test_with_openrouter():
        tests_passed += 1

    # Test 2: Without OpenRouter (fallback)
    tests_total += 1
    if await test_without_openrouter():
        tests_passed += 1

    # Test 3: Model routing
    await test_model_routing()

    # Summary


if __name__ == "__main__":
    asyncio.run(main())
