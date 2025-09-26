---
name: quickstart
description: Configure your complete Python project with smart defaults
---

# 🚀 Python Project Quickstart

Configure your entire Python project in one simple step. Answer a few questions and get a complete, production-ready setup.

## Your Task

### Step 1: Ask Project Type
**ASK**: "What type of Python project are you building?"
- 🤖 **AI Agent** - OpenAI-powered assistant with chat UI
- 🌐 **REST API** - FastAPI backend service
- 🖥️ **CLI Tool** - Command-line application
- ⏰ **Automation** - Scheduled tasks and jobs
- 📦 **Library** - Reusable Python package

Wait for answer: `ai`, `api`, `cli`, `automation`, or `library`

### Step 2: Ask Type-Specific Questions

**For AI Agent:**
- "Do you want a chat UI? (Y/N)" → Default: Y
- "Do you want RAG/document search? (Y/N)" → Default: Y

**For REST API:**
- "Database? (none/sqlite/postgresql)" → Default: sqlite
- "Authentication? (none/basic)" → Default: basic

**For CLI Tool:**
- "Config format? (yaml/json/toml)" → Default: yaml

**For Automation:**
- "Job storage? (memory/sqlite)" → Default: sqlite

**For Library:**
- No additional questions - use defaults

### Step 3: Save Configuration

Create `PROJECT_CONFIG.md` with this format:

```markdown
# Python Project Configuration

**Project Type:** [type]
**Project Name:** [directory name]
**Created:** [timestamp]

## Features

### Core Framework
- **Type:** [FastAPI/OpenAI SDK/Typer/APScheduler/Library]
- **Python:** 3.11+
- **Package Manager:** uv

### Additional Features
[Based on user choices:]
- **Database:** [if applicable]
- **Authentication:** [if applicable]
- **Chat UI:** [if AI]
- **RAG/Vector Store:** [if AI]
- **Config Format:** [if CLI]
- **Job Storage:** [if automation]

## Build Instructions
Run `/build` to create your complete project with all features.
```

### Step 4: Show Summary

```
✅ Configuration saved!

📋 Your Python [type] project will include:
  • [List all features based on choices]
  • Modern Python 3.11+ with uv package manager
  • Type hints and async support
  • Testing with pytest
  • Linting with ruff

🚀 Next step: Run /build to create your project
```

## Smart Defaults

If user just hits enter or says "default" for any question:
- **AI Agent**: Chat UI + RAG enabled
- **REST API**: SQLite + Basic auth
- **CLI Tool**: YAML config
- **Automation**: SQLite storage
- **Library**: Minimal setup

## Important Notes

- NO questions about AI provider (always OpenAI SDK)
- NO questions about vector store type (always ChromaDB if needed)
- NO multiple setup commands - just quickstart → build
- Keep it SIMPLE - maximum 3 questions per project type

## Example Interaction

```
You: /quickstart
Claude: What type of Python project are you building?
You: ai
Claude: Do you want a chat UI? (Y/N) [default: Y]
You: y
Claude: Do you want RAG/document search? (Y/N) [default: Y]
You: y
Claude: ✅ Configuration saved!

Your AI Agent project will include:
  • OpenAI SDK integration
  • Chainlit chat UI
  • ChromaDB vector store for RAG
  • Document upload and search
  • Modern Python 3.11+ with uv

🚀 Next step: Run /build to create your project
```

This is the ONLY configuration step. Everything else happens automatically in `/build`.