"""Test script for content generation with real AI."""

import asyncio
import json
import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.queen_content.agents.orchestrator import ContentOrchestrator
from src.queen_content.agents.writer import WriterAgent
from src.queen_content.core.config import settings
from src.queen_content.services.ai_client import AIClient

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def test_ai_client():
    """Test the AI client directly."""
    logger.info("Testing AI Client...")
    ai_client = AIClient()

    # Test basic generation
    response = await ai_client.generate(
        prompt="Write a single sentence in Dutch about Queen tribute bands.",
        temperature=0.7,
        max_tokens=100,
    )

    logger.info(f"AI Response: {response.content}")
    logger.info(f"Model: {response.model}")
    logger.info(f"Tokens: {response.usage.total_tokens}")
    logger.info(f"Cost: ${response.usage.estimated_cost:.4f}")

    return response.content != "This is a mock response"  # Check if real AI is working


async def test_writer_agent():
    """Test the Writer Agent with real AI."""
    logger.info("\nTesting Writer Agent...")
    writer = WriterAgent()

    # Test data
    research_data = {
        "summary": "Queen Forever is een Nederlandse tribute band die de muziek van Queen tot leven brengt met spectaculaire shows.",
        "key_insights": [
            "Spelen regelmatig in theaters door heel Nederland",
            "Bekend om hun authentieke kostuums en theatrale performance",
            "Hebben een trouwe fanbase opgebouwd",
        ],
    }

    parameters = {
        "word_count": 200,
        "style": "energetic",
        "keywords": ["Queen Forever", "tribute", "concert"],
        "target_audience": "Queen fans en liefhebbers van live muziek",
    }

    result = await writer.process(
        category="social",
        topic="Aankondiging nieuw concert in Paradiso Amsterdam",
        research_data=research_data,
        parameters=parameters,
        tone_of_voice={"style": "enthousiast", "personality": "warm"},
    )

    logger.info(f"Generated content ({result.word_count} words):")
    logger.info("-" * 50)
    logger.info(result.content)
    logger.info("-" * 50)
    logger.info(f"Model: {result.metrics.model}")
    logger.info(f"Tokens: {result.metrics.tokens}")
    logger.info(f"Cost: ${result.metrics.cost:.4f}")

    return len(result.content) > 100


async def test_full_orchestration():
    """Test the full content generation pipeline."""
    logger.info("\nTesting Full Orchestration...")
    orchestrator = ContentOrchestrator()

    # Prepare context for a band
    context = {
        "band_name": "Queen Forever",
        "band_genre": "Queen Tribute",
        "band_bio": "Queen Forever is de ultieme Queen tribute band uit Nederland, compleet met authentieke kostuums en theatrale show.",
        "tone_of_voice": {"style": "energetic", "personality": "engaging"},
        "websites": [
            {"type": "website", "url": "https://www.queenforever.nl"},
            {"type": "facebook", "url": "https://facebook.com/queenforevernl"},
        ],
    }

    parameters = {
        "word_count": 300,
        "style": "engaging",
        "keywords": ["Queen", "tribute", "concert", "Amsterdam"],
        "target_audience": "music fans",
        "include_english": False,
    }

    try:
        result = await orchestrator.process(
            band_id=1,
            category="tour_announcement",
            topic="Nieuwe tour door Nederlandse theaters in 2024",
            context=context,
            parameters=parameters,
        )

        logger.info("Orchestration Result:")
        logger.info(f"Dutch Content: {result.content_dutch[:500]}...")
        logger.info(f"Agent Chain: {json.dumps(result.agent_chain, indent=2)}")
        logger.info(f"Total Tokens: {result.generation_metrics.get('tokens_used', 0)}")
        logger.info(
            f"Quality Score: {result.quality_metrics.get('dutch_quality', {}).get('score', 'N/A')}"
        )

        return True

    except Exception as e:
        logger.error(f"Orchestration failed: {e}")
        return False


async def test_content_variations():
    """Test different content categories."""
    logger.info("\nTesting Content Variations...")
    writer = WriterAgent(temperature=0.8)  # More creative

    categories = ["blog", "social", "newsletter", "bio"]
    results = []

    for category in categories:
        logger.info(f"\nGenerating {category} content...")

        result = await writer.process(
            category=category,
            topic="Queen Forever - De beste Queen tribute band van Nederland",
            research_data={
                "summary": "Queen Forever brengt de magie van Queen terug met shows vol energie.",
                "key_insights": ["20 jaar ervaring", "Internationale erkenning"],
            },
            parameters={
                "word_count": 150,
                "style": "professional",
                "keywords": ["Queen Forever"],
                "target_audience": "music enthusiasts",
            },
        )

        logger.info(f"{category.upper()} Preview: {result.content[:200]}...")
        results.append(result)

    return all(len(r.content) > 50 for r in results)


async def main():
    """Run all tests."""
    logger.info("=" * 60)
    logger.info("CONTENT GENERATION TEST SUITE")
    logger.info("=" * 60)

    # Check API keys
    if settings.openrouter_api_key and settings.openrouter_api_key != "sk-or-...":
        logger.info("✅ OpenRouter API key configured (unified gateway)")
        logger.info(f"   Default model: {settings.default_ai_model}")
    elif settings.openai_api_key and settings.openai_api_key != "sk-...":
        logger.info("✅ OpenAI API key configured (direct)")
    elif settings.anthropic_api_key and settings.anthropic_api_key != "sk-ant-...":
        logger.info("✅ Anthropic API key configured (direct)")
    else:
        logger.warning("⚠️  No valid API keys found - using mock responses")
        logger.info("To enable real AI, configure one of:")
        logger.info("  - OPENROUTER_API_KEY (recommended - access to all models)")
        logger.info("  - OPENAI_API_KEY (for OpenAI models only)")
        logger.info("  - ANTHROPIC_API_KEY (for Claude models only)")

    # Run tests
    tests = [
        ("AI Client", test_ai_client),
        ("Writer Agent", test_writer_agent),
        ("Content Variations", test_content_variations),
    ]

    results = []
    for test_name, test_func in tests:
        try:
            logger.info(f"\n{'=' * 60}")
            logger.info(f"Running: {test_name}")
            logger.info(f"{'=' * 60}")
            success = await test_func()
            results.append((test_name, success))
            logger.info(f"✅ {test_name}: {'PASSED' if success else 'FAILED'}")
        except Exception as e:
            logger.error(f"❌ {test_name}: ERROR - {e}")
            results.append((test_name, False))

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("TEST SUMMARY")
    logger.info("=" * 60)
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        logger.info(f"{test_name}: {status}")

    passed = sum(1 for _, s in results if s)
    total = len(results)
    logger.info(f"\nTotal: {passed}/{total} tests passed")

    return passed == total


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
