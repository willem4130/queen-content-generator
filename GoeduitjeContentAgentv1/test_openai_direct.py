#!/usr/bin/env python3
"""Direct test of OpenAI API key."""

import os

import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    try:
        client = openai.OpenAI(api_key=api_key)

        # List available models - better test than retrieve
        models = list(client.models.list())

        # Show first few models
        for _model in models[:5]:
            pass

        # Try a simple completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello from Queen Content Agent!'"}
            ],
            max_tokens=20,
        )

    except openai.AuthenticationError:
        pass

    except openai.RateLimitError:
        pass

    except openai.APIError:
        pass

    except Exception:
        pass
else:
    pass
