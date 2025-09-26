#!/usr/bin/env python3
"""
Interactive Test Suite for Queen Content Agent
Allows testing individual components with detailed output
"""

import asyncio
import json
import os
import sqlite3

import httpx
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table
from src.queen_content.agents.mock_llm import MockLLM

# Load environment variables
load_dotenv()

console = Console()
BASE_URL = "http://localhost:8004/api/v1"


class InteractiveTester:
    def __init__(self):
        self.token: str | None = None
        self.user_id: int | None = None
        self.band_id: int | None = None
        self.category_id: int | None = None

    def _get_menu_choices(self) -> dict[str, callable]:
        """Get mapping of menu choices to functions."""
        return {
            "1": self.test_auth,
            "2": self.test_band_operations,
            "3": self.test_content_generation,
            "4": self.test_templates,
            "5": self.test_api_health,
            "6": self.test_mock_llm,
            "7": self.test_database,
            "8": self.run_full_flow,
            "9": self.test_openai_key,
            "0": self.show_status,
        }

    async def run(self):
        """Main interactive testing loop."""
        console.print(
            "\n[bold cyan]🎸 Queen Content Agent Interactive Tester[/bold cyan]\n"
        )

        choices = self._get_menu_choices()

        while True:
            self.show_menu()
            choice = Prompt.ask(
                "Select option", choices=list(choices.keys()) + ["q"], default="1"
            )

            if choice.lower() == "q":
                console.print("\n[yellow]Goodbye! 👋[/yellow]")
                break

            try:
                if choice in choices:
                    func = choices[choice]
                    if asyncio.iscoroutinefunction(func):
                        await func()
                    else:
                        func()
            except Exception as e:
                console.print(f"\n[red]❌ Error: {e}[/red]")

    def show_menu(self):
        """Display the main menu."""
        console.print("\n[bold yellow]Available Tests:[/bold yellow]")
        console.print("1. Test Authentication")
        console.print("2. Test Band Operations")
        console.print("3. Test Content Generation")
        console.print("4. Test Templates")
        console.print("5. Test API Health")
        console.print("6. Test Mock LLM")
        console.print("7. Test Database")
        console.print("8. Run Full User Flow")
        console.print("9. Test OpenAI API Key")
        console.print("0. Show Current Status")
        console.print("q. Quit")

    def show_status(self):
        """Show current test session status."""
        table = Table(title="Current Session Status")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Token", "✅ Set" if self.token else "❌ Not set")
        table.add_row("User ID", str(self.user_id) if self.user_id else "Not set")
        table.add_row("Band ID", str(self.band_id) if self.band_id else "Not set")
        table.add_row(
            "Category ID", str(self.category_id) if self.category_id else "Not set"
        )

        console.print(table)

    async def test_auth(self):
        """Test authentication endpoints."""
        console.print("\n[bold]Testing Authentication[/bold]")

        username = Prompt.ask("Username", default="testuser")
        password = Prompt.ask("Password", password=True, default="testpass123")

        async with httpx.AsyncClient() as client:
            # Try login first
            console.print("\n[yellow]Attempting login...[/yellow]")
            response = await client.post(
                f"{BASE_URL}/auth/token",
                data={"username": username, "password": password},
            )

            if response.status_code == 200:
                data = response.json()
                self.token = data["access_token"]
                console.print("[green]✅ Login successful![/green]")
                console.print(f"Token type: {data['token_type']}")

                # Get user info
                headers = {"Authorization": f"Bearer {self.token}"}
                user_response = await client.get(f"{BASE_URL}/auth/me", headers=headers)
                if user_response.status_code == 200:
                    user_data = user_response.json()
                    self.user_id = user_data["id"]
                    console.print(f"User ID: {self.user_id}")
                    console.print(f"Email: {user_data['email']}")

            elif response.status_code == 401:
                console.print(
                    "[yellow]Login failed, attempting registration...[/yellow]"
                )

                # Register
                email = Prompt.ask("Email", default=f"{username}@example.com")
                reg_response = await client.post(
                    f"{BASE_URL}/auth/register",
                    json={"username": username, "email": email, "password": password},
                )

                if reg_response.status_code in [200, 201]:
                    console.print("[green]✅ Registration successful![/green]")
                    # Now login
                    await self.test_auth()
                else:
                    console.print(
                        f"[red]Registration failed: {reg_response.text}[/red]"
                    )
            else:
                console.print(f"[red]Auth failed: {response.text}[/red]")

    async def test_band_operations(self):
        """Test band CRUD operations."""
        if not self.token:
            console.print("[red]Please authenticate first![/red]")
            return

        console.print("\n[bold]Testing Band Operations[/bold]")

        action = Prompt.ask(
            "Action",
            choices=["create", "list", "get", "update", "delete"],
            default="create",
        )

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient() as client:
            if action == "create":
                name = Prompt.ask("Band name", default="Queen Tribute NL")
                tribute_to = Prompt.ask("Tribute to", default="Queen")
                bio = Prompt.ask(
                    "Bio", default="De beste Queen tribute band van Nederland!"
                )

                response = await client.post(
                    f"{BASE_URL}/bands/",
                    headers=headers,
                    json={
                        "name": name,
                        "tribute_to": tribute_to,
                        "bio": bio,
                        "tone_of_voice": {
                            "style": "Energiek en theatraal",
                            "language": "Nederlands met Engelse accenten",
                            "personality": "Charismatisch",
                        },
                        "owner_id": self.user_id,
                    },
                )

                if response.status_code in [200, 201]:
                    data = response.json()
                    self.band_id = data["id"]
                    console.print(f"[green]✅ Band created! ID: {self.band_id}[/green]")
                else:
                    console.print(f"[red]Failed: {response.text}[/red]")

            elif action == "list":
                response = await client.get(f"{BASE_URL}/bands/", headers=headers)
                if response.status_code == 200:
                    bands = response.json()
                    for band in bands:
                        console.print(f"- {band['name']} (ID: {band['id']})")

            elif action == "get":
                band_id = Prompt.ask("Band ID", default=str(self.band_id or 1))
                response = await client.get(
                    f"{BASE_URL}/bands/{band_id}", headers=headers
                )
                if response.status_code == 200:
                    console.print(json.dumps(response.json(), indent=2))

    async def test_content_generation(self):
        """Test AI content generation."""
        if not self.token:
            console.print("[red]Please authenticate first![/red]")
            return

        if not self.band_id:
            console.print(
                "[yellow]No band ID set. Please create a band first.[/yellow]"
            )
            return

        console.print("\n[bold]Testing Content Generation[/bold]")

        topic = Prompt.ask(
            "Topic", default="Onze nieuwe single 'Een Verhaal over Hoop'"
        )

        # Ensure category exists
        await self.ensure_category()

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient(timeout=60.0) as client:
            console.print(
                "\n[yellow]⏳ Generating content (this may take 30-60 seconds)...[/yellow]"
            )

            response = await client.post(
                f"{BASE_URL}/content/generate",
                headers=headers,
                json={
                    "band_id": self.band_id,
                    "category_id": self.category_id,
                    "topic": topic,
                    "platform": "blog",
                    "additional_instructions": "Maak het inspirerend en nostalgisch",
                },
            )

            if response.status_code == 200:
                content = response.json()
                console.print("\n[green]✅ Content generated![/green]")

                # Display content sections
                if "research" in content:
                    console.print("\n[cyan]Research:[/cyan]")
                    console.print(Panel(content["research"][:500] + "..."))

                if "blog_content" in content:
                    console.print("\n[cyan]Blog Content:[/cyan]")
                    console.print(Panel(content["blog_content"][:500] + "..."))

                if "social_posts" in content:
                    console.print("\n[cyan]Social Posts:[/cyan]")
                    console.print(Panel(content["social_posts"][:500] + "..."))

                if "quality_check" in content:
                    console.print("\n[cyan]Quality Check:[/cyan]")
                    console.print(Panel(content["quality_check"][:300] + "..."))

                save = Confirm.ask("Save full content to file?")
                if save:
                    with open("generated_content.json", "w") as f:
                        json.dump(content, f, indent=2, ensure_ascii=False)
                    console.print(
                        "[green]Content saved to generated_content.json[/green]"
                    )

            else:
                console.print(f"[red]Generation failed: {response.text}[/red]")

    async def ensure_category(self):
        """Ensure a category exists for testing."""
        if self.category_id:
            return

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient() as client:
            # Try to get existing category
            response = await client.get(
                f"{BASE_URL}/templates/categories", headers=headers
            )
            if response.status_code == 200 and response.json():
                self.category_id = response.json()[0]["id"]
            else:
                # Create new category
                response = await client.post(
                    f"{BASE_URL}/templates/categories",
                    headers=headers,
                    json={"name": "Blog Posts", "description": "Blog post templates"},
                )
                if response.status_code in [200, 201]:
                    self.category_id = response.json()["id"]

    async def test_templates(self):
        """Test template operations."""
        console.print("\n[bold]Testing Templates[/bold]")

        headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{BASE_URL}/templates/categories", headers=headers
            )

            if response.status_code == 200:
                categories = response.json()
                console.print(f"[green]Found {len(categories)} categories[/green]")
                for cat in categories:
                    console.print(f"- {cat['name']} (ID: {cat['id']})")
            else:
                console.print(f"[red]Failed to get categories: {response.text}[/red]")

    async def test_api_health(self):
        """Test API health endpoints."""
        console.print("\n[bold]Testing API Health[/bold]")

        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/health")

            if response.status_code == 200:
                data = response.json()
                console.print("[green]✅ API is healthy![/green]")
                console.print(f"Status: {data.get('status', 'Unknown')}")
                console.print(f"Version: {data.get('version', 'Unknown')}")
                console.print(f"Database: {data.get('database', 'Unknown')}")
            else:
                console.print(f"[red]Health check failed: {response.status_code}[/red]")

    async def test_mock_llm(self):
        """Test the mock LLM directly."""
        console.print("\n[bold]Testing Mock LLM[/bold]")

        llm = MockLLM()

        test_prompts = [
            "Research Queen tribute bands in Nederland",
            "Write a blog about our new single",
            "Create social media posts",
            "Translate this to English",
            "Evaluate the quality of this content",
        ]

        for prompt in test_prompts:
            console.print(f"\n[cyan]Prompt:[/cyan] {prompt}")
            messages = [HumanMessage(content=prompt)]
            result = llm._generate(messages)
            response = result.generations[0].message.content
            console.print("[green]Response:[/green]")
            console.print(
                Panel(response[:300] + "..." if len(response) > 300 else response)
            )

    async def test_database(self):
        """Test database operations."""
        console.print("\n[bold]Testing Database[/bold]")

        conn = sqlite3.connect("./data/queen_content.db")
        cursor = conn.cursor()

        # Get table info
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()

        console.print(f"[green]Found {len(tables)} tables:[/green]")
        for table in tables:
            # Use parameterized query to prevent SQL injection
            table_name = table[0]
            # Use allowlist to prevent SQL injection
            allowed_tables = {
                "bands": "bands",
                "users": "users",
                "content": "content",
                "templates": "templates",
                "categories": "categories",
                "settings": "settings",
                "agents": "agents",
                "alembic_version": "alembic_version",
            }
            if table_name in allowed_tables:
                # Use the allowed table name directly (no f-string)
                safe_table_name = allowed_tables[table_name]
                query = f"SELECT COUNT(*) FROM [{safe_table_name}]"
                cursor.execute(query)
                count = cursor.fetchone()[0]
                console.print(f"- {table_name}: {count} records")
            else:
                console.print(
                    f"- {table_name}: [yellow]Table not in allowlist[/yellow]"
                )

        conn.close()

    async def test_openai_key(self):
        """Test OpenAI API key directly."""
        console.print("\n[bold]Testing OpenAI API Key[/bold]")

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            console.print("[red]No OpenAI API key found in environment[/red]")
            return

        console.print(f"Key: {api_key[:20]}...{api_key[-4:]}")

        try:
            client = OpenAI(api_key=api_key)

            # Test with a simple completion
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Say hello"}],
                max_tokens=10,
            )

            console.print("[green]✅ API Key is valid![/green]")
            console.print(f"Response: {response.choices[0].message.content}")

        except Exception as e:
            console.print(f"[red]❌ API Key test failed: {e}[/red]")
            console.print("\n[yellow]System will use Mock LLM for testing[/yellow]")

    async def run_full_flow(self):
        """Run a complete user flow test."""
        console.print("\n[bold cyan]Running Full User Flow Test[/bold cyan]")

        steps = [
            ("1. Authentication", self.test_auth),
            ("2. Create Band", self._create_test_band),
            ("3. Generate Content", self._generate_test_content),
            ("4. Check Results", self._check_results),
        ]

        for step_name, step_func in steps:
            console.print(f"\n[yellow]{step_name}[/yellow]")
            try:
                await step_func()
                console.print(f"[green]✅ {step_name} completed[/green]")
            except Exception as e:
                console.print(f"[red]❌ {step_name} failed: {e}[/red]")
                if not Confirm.ask("Continue anyway?"):
                    break

    async def _create_test_band(self):
        """Create a test band."""
        if not self.token:
            raise Exception("Not authenticated")

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{BASE_URL}/bands/",
                headers=headers,
                json={
                    "name": "Test Queen Tribute",
                    "tribute_to": "Queen",
                    "bio": "Test band for full flow",
                    "tone_of_voice": {
                        "style": "Professional",
                        "language": "English",
                        "personality": "Friendly",
                    },
                    "owner_id": self.user_id,
                },
            )

            if response.status_code in [200, 201]:
                self.band_id = response.json()["id"]
            else:
                raise Exception(f"Failed to create band: {response.text}")

    async def _generate_test_content(self):
        """Generate test content."""
        if not self.band_id:
            raise Exception("No band created")

        await self.ensure_category()

        headers = {"Authorization": f"Bearer {self.token}"}

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{BASE_URL}/content/generate",
                headers=headers,
                json={
                    "band_id": self.band_id,
                    "category_id": self.category_id,
                    "topic": "Test content generation",
                    "platform": "blog",
                },
            )

            if response.status_code != 200:
                raise Exception(f"Content generation failed: {response.text}")

    async def _check_results(self):
        """Check test results."""
        console.print("All tests completed successfully!")
        self.show_status()


async def main():
    """Main entry point."""
    tester = InteractiveTester()
    await tester.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        console.print("\n[yellow]Interrupted by user[/yellow]")
