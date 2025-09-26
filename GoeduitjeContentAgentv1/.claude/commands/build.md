---
name: build
description: Build your complete Python project from the saved configuration
---

# 🔨 Build Python Project

This command reads your configuration from PROJECT_CONFIG.md and builds the complete project automatically using the appropriate MCP tools.

**Prerequisites:** Run `/quickstart` first to configure your project.

## Your Task

### Step 1: CHECK for Configuration
FIRST, use the Read tool to check if PROJECT_CONFIG.md exists. If it doesn't exist, tell the user:
```
❌ No configuration found! Please run /quickstart first to configure your project.
```

### Step 2: PARSE Configuration
Read PROJECT_CONFIG.md and extract:
- Project Type (ai/api/cli/automation/library)
- Project Name (from directory name)
- Additional features based on type:
  - For AI: Chat UI (Yes/No), RAG/Documents (Yes/No)
  - For API: Database type, Authentication type
  - For CLI: Config format
  - For Automation: Job storage

Show what you're building:
```
📋 Building Python project from configuration...
   Type: [project type]
   Features: [list of features]
```

### Step 3: ORCHESTRATE MCP Tools

Based on project type, call the appropriate sequence of MCP tools:

#### For AI Projects:
```javascript
// 1. Foundation
await mcp_queen_mcp_setup_python_foundation({
  project_path: process.cwd(),
  project_type: 'ai'
})

// 2. AI Setup with OpenAI (always) and vector store if RAG enabled
const hasRag = /* check if RAG/Documents is Yes */
await mcp_queen_mcp_setup_python_ai({
  project_path: process.cwd(),
  ai_provider: 'openai',  // Always OpenAI SDK
  vector_store: hasRag ? 'chroma' : 'none',
  enable_function_calling: true
})

// 3. Chat UI if enabled
const hasChatUI = /* check if Chat UI is Yes */
if (hasChatUI) {
  await mcp_queen_mcp_setup_chainlit_ui({
    project_path: process.cwd(),
    ui_title: projectName || 'AI Assistant',
    port: 8000
  })
}

// 4. Vector Store enhancements if RAG enabled
if (hasRag) {
  await mcp_queen_mcp_setup_vector_store({
    project_path: process.cwd()
  })
}
```

#### For API Projects:
```javascript
// 1. Foundation
await mcp_queen_mcp_setup_python_foundation({
  project_path: process.cwd(),
  project_type: 'api',
  database_type: /* if specified */
})

// 2. Database and Auth if configured
const hasDatabase = /* check if database !== 'none' */
if (hasDatabase) {
  await mcp_queen_mcp_setup_python_database({
    project_path: process.cwd(),
    database_type: /* 'sqlite' or 'postgresql' */,
    auth_type: /* 'none', 'simple', or 'oauth' */
  })
}
```

#### For CLI Projects:
```javascript
// Foundation only (CLI features are in foundation)
await mcp_queen_mcp_setup_python_foundation({
  project_path: process.cwd(),
  project_type: 'cli'
})
```

#### For Automation Projects:
```javascript
// 1. Foundation
await mcp_queen_mcp_setup_python_foundation({
  project_path: process.cwd(),
  project_type: 'automation'
})

// 2. Database for job storage if configured
const hasJobStorage = /* check if job storage !== 'memory' */
if (hasJobStorage) {
  await mcp_queen_mcp_setup_python_database({
    project_path: process.cwd(),
    database_type: /* job storage type */,
    auth_type: 'none'
  })
}
```

#### For Library Projects:
```javascript
// Foundation only
await mcp_queen_mcp_setup_python_foundation({
  project_path: process.cwd(),
  project_type: 'library'
})
```

### Step 4: INSTALL Dependencies
After all MCP tools complete successfully:
```bash
uv sync
```

### Step 5: SHOW Results
Display what was created and next steps:

```
✅ Python [type] project built successfully!

📋 Created:
  • Project structure with src/[project_name]/
  • Configuration files (pyproject.toml, .env.example)
  • Type hints and async support
  [List specific features based on what was built]

📦 Dependencies installed:
  [List key dependencies based on project type]

🚀 Next steps:
  [Project-specific instructions]
```

## Project-Specific Next Steps

**For AI Projects:**
```
1. Add your OpenAI API key to .env:
   OPENAI_API_KEY=sk-...

2. Start the chat UI:
   chainlit run chainlit_app.py

3. Upload documents for RAG (if enabled):
   Drag & drop files into the chat interface

4. Test your AI agent:
   Ask questions in the chat
```

**For API Projects:**
```
1. Run database migrations (if database enabled):
   uv run alembic upgrade head

2. Start the API server:
   uv run uvicorn src.[project_name].main:app --reload

3. View API documentation:
   http://localhost:8000/docs
```

**For CLI Projects:**
```
1. Test your CLI:
   uv run python -m src.[project_name].main --help

2. Configure settings:
   Edit config.yaml (or your chosen format)
```

**For Automation Projects:**
```
1. Configure your jobs:
   Edit src/[project_name]/jobs/

2. Start the scheduler:
   uv run python -m src.[project_name].main
```

**For Library Projects:**
```
1. Run tests:
   uv run pytest

2. Build package:
   uv build
```

## Error Handling

If any MCP tool fails:
```
❌ Build failed at step: [step name]
Error: [error message]

To retry: Run /build again
To reconfigure: Run /quickstart
```

## Important Notes

- This command requires PROJECT_CONFIG.md from /quickstart
- All MCP tools are called automatically in the correct order
- Dependencies are resolved based on your configuration
- The build process is idempotent - you can run it multiple times safely

👨 **Daddy says:** Test your project immediately after building - catches issues before they compound.