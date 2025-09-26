#!/usr/bin/env python3
"""
API Health Check Script for Queen Content Agent
Verifies all components are properly configured and functioning.
"""

import asyncio
import os
import sqlite3
from typing import Any

import httpx
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


def check_environment_variables() -> dict[str, Any]:
    """Check if required environment variables are set."""
    results = {
        "OPENAI_API_KEY": False,
        "ANTHROPIC_API_KEY": False,
        "DATABASE_URL": False,
        "SECRET_KEY": False,
    }

    for key in results:
        value = os.getenv(key)
        if value:
            if "KEY" in key:
                # Mask API keys for security
                masked = value[:10] + "..." + value[-4:] if len(value) > 14 else "***"
                results[key] = masked
            else:
                results[key] = "✅ Configured"
        else:
            results[key] = "❌ Not set"

    return results


def test_openai_connection() -> dict[str, Any]:
    """Test OpenAI API connection."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"status": "❌ Failed", "error": "No API key found"}

    try:
        client = OpenAI(api_key=api_key)

        # Test with a simple completion
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {
                    "role": "user",
                    "content": "Say 'API connection successful' in 3 words.",
                },
            ],
            max_tokens=10,
        )

        return {
            "status": "✅ Connected",
            "model": "gpt-4o-mini",
            "response": response.choices[0].message.content,
        }
    except Exception as e:
        return {"status": "❌ Failed", "error": str(e)[:100]}


async def test_api_endpoints() -> dict[str, Any]:
    """Test Queen Content Agent API endpoints."""
    base_url = "http://localhost:8004/api/v1"
    results = {}

    async with httpx.AsyncClient(timeout=5.0, follow_redirects=True) as client:
        # Test health endpoint
        try:
            response = await client.get(f"{base_url}/health")
            results["Health"] = (
                f"✅ {response.status_code}"
                if response.status_code == 200
                else f"❌ {response.status_code}"
            )
        except Exception as e:
            results["Health"] = f"❌ {str(e)[:30]}"

        # Test auth endpoint
        try:
            response = await client.post(
                f"{base_url}/auth/token", data={"username": "test", "password": "test"}
            )
            results["Auth"] = f"✅ Reachable ({response.status_code})"
        except Exception as e:
            results["Auth"] = f"❌ {str(e)[:30]}"

        # Test bands listing
        try:
            response = await client.get(f"{base_url}/bands/")
            results["Bands"] = (
                f"✅ {response.status_code}"
                if response.status_code in [200, 307]
                else f"❌ {response.status_code}"
            )
        except Exception as e:
            results["Bands"] = f"❌ {str(e)[:30]}"

        # Test templates listing
        try:
            response = await client.get(f"{base_url}/templates/categories")
            results["Templates"] = (
                f"✅ {response.status_code}"
                if response.status_code in [200, 307]
                else f"❌ {response.status_code}"
            )
        except Exception as e:
            results["Templates"] = f"❌ {str(e)[:30]}"

    return results


def test_database_connection() -> dict[str, Any]:
    """Test database connection."""

    db_path = "./data/queen_content.db"

    try:
        if os.path.exists(db_path):
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # Count tables
            cursor.execute("SELECT count(*) FROM sqlite_master WHERE type='table';")
            table_count = cursor.fetchone()[0]

            # Get table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = [row[0] for row in cursor.fetchall()]

            conn.close()

            return {
                "status": "✅ Connected",
                "tables": table_count,
                "names": ", ".join(tables[:5]) + ("..." if len(tables) > 5 else ""),
            }
        return {"status": "❌ Database not found", "path": db_path}
    except Exception as e:
        return {"status": "❌ Failed", "error": str(e)[:100]}


def _print_env_results(env_results: dict[str, Any]) -> None:
    """Print environment variables results."""
    console.print("\n[bold yellow]1. Environment Variables:[/bold yellow]")

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Variable", style="cyan", no_wrap=True)
    table.add_column("Status", style="white")

    for key, value in env_results.items():
        table.add_row(key, str(value))

    console.print(table)


def _print_openai_results(openai_result: dict[str, Any]) -> None:
    """Print OpenAI connection results."""
    console.print("\n[bold yellow]2. OpenAI API Connection:[/bold yellow]")

    if openai_result["status"].startswith("✅"):
        console.print(f"   Status: [green]{openai_result['status']}[/green]")
        console.print(f"   Model: {openai_result.get('model', 'N/A')}")
        console.print(f"   Test Response: '{openai_result.get('response', 'N/A')}'")
    else:
        console.print(f"   Status: [red]{openai_result['status']}[/red]")
        console.print(f"   Error: {openai_result.get('error', 'Unknown error')}")


def _print_db_results(db_result: dict[str, Any]) -> None:
    """Print database connection results."""
    console.print("\n[bold yellow]3. Database Connection:[/bold yellow]")

    console.print(f"   Status: {db_result['status']}")
    if "tables" in db_result:
        console.print(f"   Tables: {db_result['tables']}")
        console.print(f"   Names: {db_result['names']}")
    elif "error" in db_result:
        console.print(f"   Error: {db_result['error']}")


def _print_api_results(api_results: dict[str, Any]) -> None:
    """Print API endpoints results."""
    console.print("\n[bold yellow]4. API Endpoints:[/bold yellow]")

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Endpoint", style="cyan", no_wrap=True)
    table.add_column("Status", style="white")

    for endpoint, status in api_results.items():
        table.add_row(endpoint, status)

    console.print(table)


def _print_summary(
    env_results: dict[str, Any],
    openai_result: dict[str, Any],
    db_result: dict[str, Any],
) -> None:
    """Print health check summary."""
    console.print("\n" + "=" * 60)
    console.print("[bold cyan]📊 Summary:[/bold cyan]")

    issues = []

    # Check for critical issues
    if not str(env_results["OPENAI_API_KEY"]).startswith("sk-"):
        issues.append("• OpenAI API key not configured")

    if openai_result["status"].startswith("❌"):
        issues.append("• OpenAI API connection failed")

    if db_result["status"].startswith("❌"):
        issues.append("• Database connection failed")

    if issues:
        console.print("\n[bold red]⚠️  Issues Found:[/bold red]")
        for issue in issues:
            console.print(f"   {issue}")
        console.print(
            "\n[yellow]Please check your .env file and ensure all services are running.[/yellow]"
        )
    else:
        console.print("\n[bold green]✅ All systems operational![/bold green]")
        console.print("   The Queen Content Agent API is ready for use.")

    console.print(
        "\n[dim]Run 'uv run python test_ai_generation.py' to test content generation.[/dim]\n"
    )


def main():
    """Run all health checks."""
    console.print("\n[bold cyan]🏥 Queen Content Agent Health Check[/bold cyan]\n")
    console.print("=" * 60)

    # Run all checks
    env_results = check_environment_variables()
    openai_result = test_openai_connection()
    db_result = test_database_connection()
    api_results = asyncio.run(test_api_endpoints())

    # Print results
    _print_env_results(env_results)
    _print_openai_results(openai_result)
    _print_db_results(db_result)
    _print_api_results(api_results)
    _print_summary(env_results, openai_result, db_result)


if __name__ == "__main__":
    main()
