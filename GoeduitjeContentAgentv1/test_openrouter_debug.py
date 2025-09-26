#!/usr/bin/env python3
"""Debug OpenRouter integration."""

from dotenv import load_dotenv
from src.queen_content.services.ai_client import AIClient

# Load environment variables
load_dotenv()


def debug_config():
    client = AIClient()

    if client.openrouter_client:
        pass


if __name__ == "__main__":
    debug_config()
