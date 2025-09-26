#!/usr/bin/env python3
"""
Test script for the Queen Content Agent AI implementation.
Tests the complete content generation pipeline with real AI agents.
"""

import asyncio
import os

import httpx
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_URL = "http://localhost:8004/api/v1"


async def test_ai_content_generation():
    """Test the complete AI content generation pipeline."""

    async with httpx.AsyncClient(timeout=60.0, follow_redirects=True) as client:
        # Step 1: Register a test user
        register_response = await client.post(
            f"{BASE_URL}/auth/register",
            json={
                "email": "ai_test@queencontent.com",
                "username": "ai_test_user",
                "password": "testpassword123",
                "full_name": "AI Test User",
            },
        )

        if register_response.status_code == 200:
            user_info = register_response.json()
            user_id = user_info["id"]
            # Now login to get the token
            login_response = await client.post(
                f"{BASE_URL}/auth/token",
                data={
                    "username": "ai_test@queencontent.com",
                    "password": "testpassword123",
                },
            )
            if login_response.status_code == 200:
                user_data = login_response.json()
                token = user_data["access_token"]
            else:
                return
        elif register_response.status_code == 400:
            # User might already exist, try logging in
            login_response = await client.post(
                f"{BASE_URL}/auth/token",
                data={
                    "username": "ai_test@queencontent.com",
                    "password": "testpassword123",
                },
            )
            if login_response.status_code == 200:
                user_data = login_response.json()
                token = user_data["access_token"]
                # Get user ID from the token or fetch user info
                # For now, we'll use a placeholder
                user_id = 1  # Assuming first user
            else:
                return
        else:
            return

        # Set authorization header
        headers = {"Authorization": f"Bearer {token}"}

        # Define user_id variable for band creation
        if "user_id" not in locals():
            user_id = 1  # Default to 1 if we couldn't get it

        # Step 2: Create a test band
        band_response = await client.post(
            f"{BASE_URL}/bands/",
            json={
                "name": "De Testband",
                "tribute_to": "Queen",  # Required field
                "bio": "Een fantastische Nederlandse tribute band die de muziek van Queen tot leven brengt met Nederlandse flair.",
                "usp": "De enige Nederlandse Queen tribute band met authentieke kostuums en theatrale shows",
                "vision": "We willen de magie van Queen naar het Nederlandse publiek brengen",
                "tone_of_voice": {
                    "style": "Energiek en theatraal",
                    "language": "Nederlands met Engelse accenten",
                    "personality": "Charismatisch en meeslepend",
                },
                "brand_guidelines": {
                    "colors": ["Goud", "Zwart", "Paars"],
                    "fonts": ["Bold", "Classic"],
                    "imagery": "Koninklijk en rock-inspired",
                },
                "owner_id": user_id,  # Use the authenticated user's ID
            },
            headers=headers,
        )

        if band_response.status_code == 200:
            band_data = band_response.json()
            band_id = band_data["id"]
        else:
            # Try to get existing band
            bands_response = await client.get(f"{BASE_URL}/bands/", headers=headers)
            if bands_response.status_code == 200:
                bands = bands_response.json()
                if bands:
                    band_id = bands[0]["id"]
                else:
                    return
            else:
                return

        # Step 3: Create a content category
        category_response = await client.post(
            f"{BASE_URL}/templates/categories/",
            json={
                "name": "Blog Artikel",
                "description": "Blog artikelen voor de band website",
            },
            headers=headers,
        )

        if category_response.status_code == 200:
            category_data = category_response.json()
            category_id = category_data["id"]
        else:
            # Try to get existing category
            categories_response = await client.get(
                f"{BASE_URL}/templates/categories/", headers=headers
            )
            if categories_response.status_code == 200:
                categories = categories_response.json()
                if categories:
                    category_id = categories[0]["id"]
                else:
                    return
            else:
                return

        # Step 4: Test AI content generation

        # Check if API keys are configured
        if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
            pass

        content_response = await client.post(
            f"{BASE_URL}/content/generate",
            json={
                "band_id": band_id,
                "category_id": category_id,
                "topic": "Onze nieuwe single release - Een verhaal over hoop",
                "language": "both",
                "parameters": {
                    "word_count": 300,
                    "style": "inspirerend en persoonlijk",
                    "keywords": ["nieuwe single", "hoop", "Nederlandse muziek", "2024"],
                    "target_audience": "Fans van Nederlandse popmuziek",
                },
            },
            headers=headers,
        )

        if content_response.status_code == 200:
            content_data = content_response.json()

            # Display results

            # Dutch content
            dutch_content = content_data.get("content_dutch", "")
            if dutch_content and not dutch_content.startswith("[Generated"):
                pass
            else:
                pass

            # English content
            if content_data.get("content_english"):
                english_content = content_data["content_english"]
                if not english_content.startswith("[Generated"):
                    pass

            # Agent chain
            if "agent_chain" in content_data:
                agent_chain = content_data["agent_chain"]
                if isinstance(agent_chain, dict) and "error" in agent_chain:
                    pass
                elif isinstance(agent_chain, list):
                    for agent in agent_chain:
                        if isinstance(agent, dict):
                            if "output_summary" in agent:
                                pass

            # Generation metrics
            if "generation_metrics" in content_data:
                metrics = content_data["generation_metrics"]

        else:
            return

        # Step 5: Test content retrieval
        get_response = await client.get(
            f"{BASE_URL}/content/{content_data['id']}", headers=headers
        )

        if get_response.status_code == 200:
            pass
        else:
            pass

        # Step 6: List all content for the band
        list_response = await client.get(
            f"{BASE_URL}/content/band/{band_id}", headers=headers
        )

        if list_response.status_code == 200:
            contents = list_response.json()
        else:
            pass

    # Summary

    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        pass


if __name__ == "__main__":
    asyncio.run(test_ai_content_generation())
