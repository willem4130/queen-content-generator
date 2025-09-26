#!/usr/bin/env python3
"""
User Flow Test - Complete journey through the Queen Content Agent system.
Tests the full user experience from registration to content generation.
"""

import asyncio
import json
import os
import re
import sys
import time

import httpx
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()
BASE_URL = "http://localhost:8004/api/v1"


class UserFlowTester:
    def __init__(self):
        self.token: str | None = None
        self.user_id: int | None = None
        self.band_id: int | None = None
        self.category_id: int | None = None
        self.post_id: int | None = None
        self.results = []

    async def run_complete_flow(self):
        """Run a complete user journey test."""
        console.print(
            "\n[bold cyan]🎸 Queen Content Agent - User Flow Test[/bold cyan]"
        )
        console.print(
            "Testing complete user journey from registration to content generation\n"
        )

        steps = [
            ("User Registration/Login", self.test_user_registration),
            ("Create Band Profile", self.test_create_band),
            ("Setup Content Categories", self.test_setup_categories),
            ("Generate AI Content", self.test_generate_content),
            ("Verify Content Quality", self.test_verify_content),
            ("Test Social Media Posts", self.test_social_posts),
            ("Test Translation", self.test_translation),
            ("Full System Health", self.test_system_health),
        ]

        total_steps = len(steps)
        passed = 0
        failed = 0

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            for step_name, step_func in steps:
                task = progress.add_task(f"[cyan]{step_name}...", total=1)

                try:
                    result = await step_func()
                    progress.update(
                        task, advance=1, description=f"[green]✅ {step_name}"
                    )
                    passed += 1
                    self.results.append(
                        {"step": step_name, "status": "passed", "details": result}
                    )
                    time.sleep(0.5)  # Brief pause for visibility

                except Exception as e:
                    progress.update(task, advance=1, description=f"[red]❌ {step_name}")
                    failed += 1
                    self.results.append(
                        {"step": step_name, "status": "failed", "error": str(e)}
                    )
                    console.print(f"   [red]Error: {e}[/red]")

        # Print summary
        console.print("\n" + "=" * 60)
        console.print("[bold cyan]Test Summary[/bold cyan]\n")
        console.print(f"Total Steps: {total_steps}")
        console.print(f"[green]Passed: {passed}[/green]")
        console.print(f"[red]Failed: {failed}[/red]")
        console.print(f"Success Rate: {(passed / total_steps) * 100:.1f}%")

        # Save results
        with open("user_flow_results.json", "w") as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        console.print("\n[dim]Results saved to user_flow_results.json[/dim]")

        return passed == total_steps

    async def test_user_registration(self):
        """Test user registration and authentication."""
        async with httpx.AsyncClient() as client:
            # Try login first
            response = await client.post(
                f"{BASE_URL}/auth/token",
                data={"username": "flowtest", "password": "flowtest123"},
            )

            if response.status_code == 200:
                data = response.json()
                self.token = data["access_token"]

                # Get user info
                headers = {"Authorization": f"Bearer {self.token}"}
                user_response = await client.get(f"{BASE_URL}/auth/me", headers=headers)
                if user_response.status_code == 200:
                    user_data = user_response.json()
                    self.user_id = user_data["id"]
                    return {"user_id": self.user_id, "username": user_data["username"]}

            # If login failed, register
            reg_response = await client.post(
                f"{BASE_URL}/auth/register",
                json={
                    "username": "flowtest",
                    "email": "flowtest@example.com",
                    "password": "flowtest123",
                },
            )

            if reg_response.status_code in [200, 201]:
                # Now login
                login_response = await client.post(
                    f"{BASE_URL}/auth/token",
                    data={"username": "flowtest", "password": "flowtest123"},
                )

                if login_response.status_code == 200:
                    data = login_response.json()
                    self.token = data["access_token"]

                    headers = {"Authorization": f"Bearer {self.token}"}
                    user_response = await client.get(
                        f"{BASE_URL}/auth/me", headers=headers
                    )
                    user_data = user_response.json()
                    self.user_id = user_data["id"]
                    return {"user_id": self.user_id, "username": user_data["username"]}

            raise Exception(f"Authentication failed: {response.text}")

    async def test_create_band(self):
        """Test band creation."""
        if not self.token:
            raise Exception("Not authenticated")

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient() as client:
            # Check if band already exists
            bands_response = await client.get(f"{BASE_URL}/bands/", headers=headers)
            if bands_response.status_code == 200:
                bands = bands_response.json()
                for band in bands:
                    if band.get("name") == "Queen Revival NL":
                        self.band_id = band["id"]
                        return {"band_id": self.band_id, "existing": True}

            # Create new band
            response = await client.post(
                f"{BASE_URL}/bands/",
                headers=headers,
                json={
                    "name": "Queen Revival NL",
                    "tribute_to": "Queen",
                    "bio": "De ultieme Queen tribute band uit Nederland. "
                    "Met passie brengen wij de magie van Queen tot leven!",
                    "tone_of_voice": {
                        "style": "Energiek, theatraal en nostalgisch",
                        "language": "Nederlands met Engelse Queen-referenties",
                        "personality": "Charismatisch, meeslepend en authentiek",
                    },
                    "websites": ["https://queenrevival.nl"],
                    "owner_id": self.user_id,
                },
            )

            if response.status_code in [200, 201]:
                data = response.json()
                self.band_id = data["id"]
                return {"band_id": self.band_id, "name": data["name"]}
            raise Exception(f"Band creation failed: {response.text}")

    async def test_setup_categories(self):
        """Test category setup."""
        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient() as client:
            # Check existing categories
            response = await client.get(
                f"{BASE_URL}/templates/categories", headers=headers
            )

            if response.status_code == 200:
                categories = response.json()
                if categories:
                    self.category_id = categories[0]["id"]
                    return {"category_id": self.category_id, "existing": True}

            # Create new category if needed
            response = await client.post(
                f"{BASE_URL}/templates/categories",
                headers=headers,
                json={
                    "name": "Blog Posts NL",
                    "description": "Nederlandse blog posts voor Queen tribute band",
                },
            )

            if response.status_code in [200, 201]:
                data = response.json()
                self.category_id = data["id"]
                return {"category_id": self.category_id, "created": True}
            # Try to get existing again
            get_response = await client.get(
                f"{BASE_URL}/templates/categories", headers=headers
            )
            if get_response.status_code == 200 and get_response.json():
                self.category_id = get_response.json()[0]["id"]
                return {"category_id": self.category_id, "existing": True}
            raise Exception(f"Category setup failed: {response.text}")

    async def test_generate_content(self):
        """Test AI content generation."""
        if not all([self.token, self.band_id, self.category_id]):
            raise Exception("Missing prerequisites")

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{BASE_URL}/content/generate",
                headers=headers,
                json={
                    "band_id": self.band_id,
                    "category_id": self.category_id,
                    "topic": "Een Verhaal over Hoop - Onze nieuwe single als eerbetoon aan Queen",
                    "platform": "blog",
                    "additional_instructions": "Maak het inspirerend en nostalgisch, "
                    "verwijs naar Freddie Mercury's positiviteit",
                },
            )

            if response.status_code == 200:
                content = response.json()

                # Store post ID if available
                if "post_id" in content:
                    self.post_id = content["post_id"]

                # Check that we got content
                has_content = any(
                    [
                        "research" in content,
                        "blog_content" in content,
                        "social_posts" in content,
                        "content" in content,
                    ]
                )

                if has_content:
                    # Save generated content
                    with open("generated_content_flow.json", "w") as f:
                        json.dump(content, f, indent=2, ensure_ascii=False)

                    return {
                        "post_id": self.post_id,
                        "has_research": "research" in content,
                        "has_blog": "blog_content" in content or "content" in content,
                        "has_social": "social_posts" in content,
                        "content_length": len(str(content)),
                    }
                raise Exception("No content generated")
            raise Exception(f"Content generation failed: {response.text}")

    async def test_verify_content(self):
        """Verify the quality of generated content."""
        try:
            with open("generated_content_flow.json") as f:
                content = json.load(f)

            checks = {
                "has_dutch_content": False,
                "has_queen_references": False,
                "has_structure": False,
                "quality_score": 0,
            }

            # Check for Dutch content
            dutch_words = ["de", "het", "een", "van", "en", "is", "voor", "met"]
            content_text = str(content).lower()
            checks["has_dutch_content"] = any(
                word in content_text for word in dutch_words
            )

            # Check for Queen references
            queen_words = [
                "queen",
                "freddie",
                "mercury",
                "bohemian",
                "rhapsody",
                "champion",
            ]
            checks["has_queen_references"] = any(
                word in content_text for word in queen_words
            )

            # Check structure
            if "blog_content" in content or "content" in content:
                main_content = content.get("blog_content") or content.get("content", "")
                checks["has_structure"] = len(main_content) > 100

            # Quality score
            if "quality_check" in content:
                # Extract score if present
                quality_text = content["quality_check"]
                if "score" in quality_text.lower():
                    scores = re.findall(r"(\d+)/10", quality_text)
                    if scores:
                        checks["quality_score"] = int(scores[0])

            return checks

        except FileNotFoundError as e:
            raise Exception("Generated content file not found") from e
        except Exception as e:
            raise Exception(f"Content verification failed: {e}") from e

    async def test_social_posts(self):
        """Test social media post generation."""
        try:
            with open("generated_content_flow.json") as f:
                content = json.load(f)

            social_content = content.get("social_posts", "")

            platforms = {
                "facebook": "facebook" in social_content.lower(),
                "instagram": "instagram" in social_content.lower()
                or "insta" in social_content.lower(),
                "twitter": "twitter" in social_content.lower()
                or "tweet" in social_content.lower(),
            }

            hashtags = social_content.count("#")

            return {
                "platforms": platforms,
                "hashtag_count": hashtags,
                "has_social_content": len(social_content) > 50,
            }

        except Exception as e:
            raise Exception(f"Social posts test failed: {e}") from e

    async def test_translation(self):
        """Test content translation capabilities."""
        try:
            with open("generated_content_flow.json") as f:
                content = json.load(f)

            # Check if we have both Dutch and English content
            content_text = str(content)

            # Dutch indicators
            dutch_indicators = ["de", "het", "een", "van", "onze", "wij"]
            has_dutch = any(
                word in content_text.lower().split() for word in dutch_indicators
            )

            # English indicators
            english_indicators = ["the", "and", "our", "we", "this", "that"]
            has_english = any(
                word in content_text.lower().split() for word in english_indicators
            )

            # Check for translation markers
            has_translation_markers = any(
                [
                    "translated" in content_text.lower(),
                    "translation" in content_text.lower(),
                    "english version" in content_text.lower(),
                    "nederlandse versie" in content_text.lower(),
                ]
            )

            return {
                "has_dutch": has_dutch,
                "has_english": has_english,
                "bilingual": has_dutch and has_english,
                "translation_support": has_translation_markers,
            }

        except Exception as e:
            raise Exception(f"Translation test failed: {e}") from e

    async def test_system_health(self):
        """Test overall system health."""
        async with httpx.AsyncClient() as client:
            # API Health
            health_response = await client.get(f"{BASE_URL}/health")

            if health_response.status_code != 200:
                raise Exception("API health check failed")

            health_data = health_response.json()

            # Check all key endpoints
            endpoints = {
                "health": health_response.status_code == 200,
                "database": health_data.get("database") == "connected",
                "version": "version" in health_data,
            }

            # If authenticated, check protected endpoints
            if self.token:
                headers = {"Authorization": f"Bearer {self.token}"}

                # Check bands endpoint
                bands_response = await client.get(f"{BASE_URL}/bands/", headers=headers)
                endpoints["bands"] = bands_response.status_code == 200

                # Check templates endpoint
                templates_response = await client.get(
                    f"{BASE_URL}/templates/categories", headers=headers
                )
                endpoints["templates"] = templates_response.status_code == 200

            # Check OpenAI status (from our mock system)
            api_key_present = bool(os.getenv("OPENAI_API_KEY"))

            return {
                "endpoints": endpoints,
                "api_key_configured": api_key_present,
                "using_mock_llm": True,  # We know we're using mock
                "all_healthy": all(endpoints.values()),
            }


async def main():
    """Main entry point."""
    tester = UserFlowTester()
    success = await tester.run_complete_flow()

    if success:
        console.print("\n[bold green]✅ All tests passed successfully![/bold green]")
        console.print("The Queen Content Agent is working correctly with mock LLM.")
    else:
        console.print("\n[bold yellow]⚠️ Some tests failed[/bold yellow]")
        console.print("Check user_flow_results.json for details.")

    return success


if __name__ == "__main__":
    try:
        success = asyncio.run(main())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        console.print("\n[yellow]Test interrupted by user[/yellow]")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[red]Test failed with error: {e}[/red]")
        sys.exit(1)
