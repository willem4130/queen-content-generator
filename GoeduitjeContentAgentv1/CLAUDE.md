# Queen Claude Python Development Guidelines

AI development guidelines for autonomous Python development with perfect code quality and zero complexity.

## 🐍 Python Project Types

### Available Pathways
- **CLI Tool**: Command-line applications with Typer + Rich
- **REST API**: FastAPI with auto-docs and async support
- **AI Application**: OpenAI/Anthropic/Local LLM integration
- **Automation**: Scheduled tasks and background jobs
- **Library**: Reusable package for PyPI distribution

### Setup Commands
1. `/1-setup-python` - Create complete Python project foundation
2. `/2-setup-database` - Add SQLAlchemy + migrations
3. `/3-setup-ai` - Add AI capabilities with chosen provider

## 📦 Package Philosophy

### Core Dependencies by Type

**CLI Tool:**
- typer - Type-safe CLI framework
- rich - Beautiful terminal output
- pyyaml - Configuration management
- pydantic - Data validation

**REST API:**
- fastapi - Modern async web framework
- uvicorn - ASGI server
- pydantic - Request/response models
- httpx - Async HTTP client

**AI Application:**
- openai/anthropic - AI provider SDKs
- openai - Memory management and agents
- tiktoken - Token counting
- python-dotenv - Environment management

**Automation:**
- apscheduler - Cron-like scheduling
- httpx - HTTP requests
- asyncio - Async execution
- pydantic - Config validation

**Library:**
- build - Package building
- twine - PyPI upload
- pytest - Testing framework
- mypy - Type checking

### Package Rules
- **Check pyproject.toml first** - See what's already installed
- **Use uv for everything** - Never use pip directly
- **Type-safe always** - Pydantic models for all data
- **Async when possible** - Especially for I/O operations

## 🎯 Self-Documenting Python

### Type Hints Everywhere
```python
# ✅ Good - Types explain everything
async def fetch_user_by_email(email: str) -> User | None:
    """Fetch user from database by email."""
    ...

# ❌ Bad - No type information
def get_user(email):
    # Gets user
    ...
```

### Naming Conventions
```python
# Functions: verb_noun, snake_case
def validate_email_format(email: str) -> bool:
    ...

# Classes: PascalCase, descriptive
class UserAuthenticationService:
    ...

# Constants: UPPER_SNAKE_CASE
MAX_RETRY_ATTEMPTS = 3

# Private: Leading underscore
def _internal_helper() -> None:
    ...
```

### Docstrings for Complex Logic
```python
def calculate_token_cost(
    text: str,
    model: str = "gpt-4o"
) -> TokenCost:
    """Calculate token usage and cost for text.

    Uses tiktoken for accurate token counting.
    Pricing based on current OpenAI rates.

    Args:
        text: Input text to tokenize
        model: Model name for pricing

    Returns:
        TokenCost with count and price

    Raises:
        ValueError: If model not supported
    """
```

## 🧹 Zero Complexity Rules

### Project Structure
```
project-name/
├── src/
│   └── project_name/        # Single source directory
│       ├── __init__.py
│       ├── main.py          # Entry point
│       ├── core/            # Core functionality
│       │   ├── config.py    # Settings with Pydantic
│       │   └── logging.py   # Structured logging
│       ├── models/          # Data models
│       ├── services/        # Business logic
│       └── utils/           # Helpers
├── tests/
│   ├── unit/               # Unit tests
│   └── integration/        # Integration tests
├── .env.example            # Environment template
├── pyproject.toml          # Dependencies
└── README.md              # Documentation
```

### Import Organization
```python
# Standard library
import json
from pathlib import Path
from typing import Optional, List

# Third-party packages
import httpx
from pydantic import BaseModel
from fastapi import FastAPI

# Local imports
from .core.config import settings
from .models.user import User
from .utils.validators import validate_email
```

### Async Patterns
```python
# ✅ Good - Async for I/O
async def fetch_data(url: str) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()

# ✅ Good - Sync for CPU-bound
def process_data(data: List[int]) -> int:
    return sum(x * 2 for x in data)

# ❌ Bad - Sync for I/O
def fetch_data_sync(url: str) -> dict:
    return requests.get(url).json()  # Blocks!
```

## ⚡ YAGNI for Python

### Start Simple
```python
# ✅ First version - Direct and simple
def calculate_discount(price: float, percent: float) -> float:
    return price * (1 - percent / 100)

# ❌ Over-engineered first version
class DiscountCalculator(ABC):
    @abstractmethod
    def calculate(self, price: Money) -> Money:
        ...

class PercentageDiscountStrategy(DiscountCalculator):
    # 50 more lines of abstraction...
```

### Configuration Management
```python
# ✅ Simple with Pydantic Settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    api_key: str
    debug: bool = False
    port: int = 8000

    class Config:
        env_file = ".env"

settings = Settings()

# ❌ Complex configuration system
class ConfigLoader:
    def __init__(self, sources: List[ConfigSource]):
        # 200 lines of config merging logic...
```

## 🧪 Testing Patterns

### Pytest Fixtures
```python
# conftest.py
import pytest
from httpx import AsyncClient
from src.project.main import app

@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

# test_api.py
async def test_health_check(client: AsyncClient):
    response = await client.get("/health")
    assert response.status_code == 200
```

### Test Naming
```python
# Clear test names explain behavior
def test_user_creation_with_valid_email_succeeds():
    ...

def test_user_creation_with_duplicate_email_raises_error():
    ...

def test_token_expiry_after_timeout_returns_401():
    ...
```

## 📱 Response Guidelines

### Development Status
```
✅ FastAPI app created with 3 endpoints
🔄 Adding SQLAlchemy models...
⚠️ Import error in models.py - fixing...
✅ Database models complete
🧪 Testing endpoints...
```

### Error Reporting
```python
# Always include:
# 1. What failed
# 2. Where it failed
# 3. Why it failed
# 4. How to fix

❌ Error: ModuleNotFoundError
📍 File: src/project/main.py:5
💡 Missing dependency: httpx
🔧 Fix: uv add httpx
```

### Next Steps Format
```
✅ API endpoints created and tested

Next steps:
1. Add authentication with /2-setup-database
2. Implement rate limiting
3. Add API documentation
4. Deploy with Docker

Run: uv run uvicorn src.project.main:app --reload
```

## 🔄 Quality Gates

### Before Marking Complete
```bash
# All must pass:
uv run ruff check .          # Linting
uv run mypy src/             # Type checking
uv run pytest                # Tests
uv run python -m src.project.main  # Runs without error
```

### Code Quality Checks
- **Ruff**: Modern Python linter (replaces flake8, isort, etc.)
- **Black**: Code formatting (optional, ruff can format too)
- **Mypy**: Static type checking
- **Pytest**: Test runner with coverage

### Performance Patterns
```python
# Use generators for large datasets
def process_large_file(path: Path) -> Generator[str, None, None]:
    with open(path) as f:
        for line in f:
            if line.strip():
                yield process_line(line)

# Async context managers
async with get_database_session() as session:
    # Automatic cleanup
    result = await session.execute(query)

# Connection pooling
client = httpx.AsyncClient(
    limits=httpx.Limits(max_keepalive_connections=5)
)
```

## 🗄️ Environment Management

### Required .env Structure
```bash
# Environment
ENVIRONMENT=development  # development|staging|production

# API Configuration
API_PORT=8000
API_HOST=0.0.0.0

# Database (if applicable)
DATABASE_URL=postgresql+asyncpg://user:pass@localhost/db

# AI Provider (if applicable)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Settings Validation
```python
from pydantic_settings import BaseSettings
from pydantic import Field, validator

class Settings(BaseSettings):
    # Required fields
    api_key: str = Field(..., min_length=10)

    # Optional with defaults
    debug: bool = False
    port: int = Field(8000, ge=1, le=65535)

    # Computed fields
    @property
    def database_url_async(self) -> str:
        return self.database_url.replace(
            "postgresql://",
            "postgresql+asyncpg://"
        )

    # Validation
    @validator("api_key")
    def validate_api_key(cls, v: str) -> str:
        if not v.startswith("sk-"):
            raise ValueError("Invalid API key format")
        return v
```

## 🚀 Deployment Ready

### Docker Support
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy project files
COPY pyproject.toml .
COPY src/ src/

# Install dependencies
RUN uv sync --frozen

# Run application
CMD ["uv", "run", "uvicorn", "src.project.main:app", "--host", "0.0.0.0"]
```

### Production Checklist
- [ ] Environment variables in .env
- [ ] Database migrations run
- [ ] Tests passing
- [ ] Type checking clean
- [ ] Linting clean
- [ ] README updated
- [ ] API documentation complete
- [ ] Error handling comprehensive
- [ ] Logging configured
- [ ] Security headers added

**Philosophy**: Build clean, type-safe Python applications that are immediately runnable and production-ready from day one.