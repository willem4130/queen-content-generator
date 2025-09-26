---
name: check
description: Verify code quality, run tests, and ensure production readiness
---

**THIS IS NOT A REPORTING TASK - THIS IS A FIXING TASK!**

# ✅ /check ARGUMENTS$

**🚨 CRITICAL PARALLEL EXECUTION REQUIREMENT:**
This command MUST spawn ALL agents IN PARALLEL using single messages with multiple Task tool invocations.
NEVER spawn agents sequentially - this defeats the purpose of comprehensive quality verification.

## Arguments Integration

**Task**: ARGUMENTS$

Apply to: store_daddy: Store specific files/areas to check and quality requirements

**For any tasks created during issue fixing, use scope: 'maintenance'**

---

## Quality Verification & Fixing

**CRITICAL: Use PARALLEL spawning - ALL agents in ONE message:**
```
"I found issues across the codebase. Spawning multiple agents IN PARALLEL to fix all these issues:
- pythonking: Fix Python/dependency/configuration issues in [config files with issues]
- debugpy: Fix test failures and runtime errors in files A, B, C
- fastapi_backend: Fix API/backend issues in endpoints D, E, F
- debugpy (additional): Fix remaining type/linting errors in files G, H, I

Spawning all agents simultaneously now..."
[Use single message with multiple Task tool invocations]
```

## Comprehensive Validation

**CRITICAL: Spawn ALL validation agents IN PARALLEL - single message, multiple tools:**
```
"Spawning agents IN PARALLEL to validate everything is working:
- pythonking: Run all tests and fix any failures (Python specialist)
- fastapi_backend: Validate all API endpoints and database connections
- debugpy: Check for runtime errors and edge cases
- pythonking: Verify build processes and deployment readiness

Spawning all validation agents simultaneously now..."
[MUST use single message with multiple Task tool invocations]
```

**CRITICAL: Use Specialized Language Agents Based on Tech Stack:**
- **Python projects** → use **pythonking** agent for all Python development tasks
- **FastAPI/API projects** → use **fastapi_backend** agent for all API-related tasks
- **CLI applications** → use **pythonking** agent for CLI-specific functionality
- **Data science projects** → use **pythonking** agent with focus on data processing
- **Debugging/errors** → use **debugpy** agent for all error resolution tasks
- **Mixed/Unknown** → use **pythonking** as primary since this is a Python project

**NEVER use generic agents when specialists are available!**

## Python Quality Checks

### Code Quality
```bash
# Linting and formatting
uv run ruff check .          # Check for linting issues
uv run ruff format .         # Format code automatically
uv run ruff check . --fix    # Auto-fix issues where possible

# Type checking
uv run mypy src/             # Static type analysis
uv run mypy tests/           # Type check tests too
```

### Testing
```bash
# Test execution
uv run pytest               # Run all tests
uv run pytest -v            # Verbose output
uv run pytest --cov         # With coverage
uv run pytest --cov-report=html  # HTML coverage report

# Specific test categories
uv run pytest tests/unit/           # Unit tests only
uv run pytest tests/integration/    # Integration tests
uv run pytest -k "test_api"        # Tests matching pattern
```

### Security
```bash
# Security scanning
uv run bandit -r src/       # Security vulnerability scan
uv run safety check         # Check for known vulnerabilities
```

## Success Criteria

**YOU ARE NOT DONE UNTIL:**
- ✅ **Ruff passes** with ZERO warnings: `uv run ruff check .`
- ✅ **Format is consistent**: `uv run ruff format . && git diff --exit-code`
- ✅ **Types are correct**: `uv run mypy src/` passes completely
- ✅ **ALL tests pass**: `uv run pytest` with 100% success rate
- ✅ **Security checks pass**: `uv run bandit -r src/` clean
- ✅ **Application runs**: Python app starts without errors
- ✅ **APIs respond**: FastAPI endpoints return expected responses
- ✅ **Dependencies current**: No outdated/vulnerable packages

## Failure Response Protocol

**🚨 PARALLEL EXECUTION RULE:**
- NEVER: Spawn agent 1, wait for result, spawn agent 2...
- ALWAYS: Spawn ALL agents in ONE message with multiple tool calls
- Example: One message → 4 Task tool invocations → All run in parallel

**When issues are found:**
1. **IMMEDIATELY SPAWN AGENTS IN PARALLEL** to fix issues simultaneously
2. **FIX EVERYTHING** - address EVERY issue, no matter how "minor"
3. **VERIFY** - re-run all checks after fixes
4. **REPEAT** - if new issues found, spawn more agents IN PARALLEL and fix those too
5. **NO STOPPING** - keep working until ALL checks show ✅ GREEN

## Common Python Issues & Fixes

### Import Errors
```python
# Fix relative imports
from .models import User          # Relative import
from myproject.models import User # Absolute import

# Fix circular imports
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .models import User
```

### Type Issues
```python
# Add proper type hints
def process_data(items: list[str]) -> list[str]:
    return [item.upper() for item in items]

# Handle Optional types
from typing import Optional
def get_user(user_id: int) -> Optional[User]:
    return db.get(User, user_id)
```

### Async Issues
```python
# Proper async/await usage
async def fetch_data() -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get("/api/data")
        return response.json()
```

## Final Verification

- Execute all tests and linting: `uv run pytest && uv run ruff check . && uv run mypy src/`
- Verify the application actually runs: `uv run python src/main.py` or `uv run uvicorn main:app`
- Check all critical functionality works (API endpoints, CLI commands, etc.)
- Store results with store_daddy for future reference

---

**Core principle: Fix everything until all quality checks pass completely. Use parallel agent execution for maximum efficiency.**
