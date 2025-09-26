# Queen Content Agent v1

AI-powered social media content generation system for tribute bands. This system uses multiple specialized agents to create world-class social media content in Dutch and English, incorporating band context, tone of voice, and best practices learned from analytics.

## 🚀 Architecture

- **Backend**: FastAPI with async support
- **Frontend**: Next.js with TypeScript
- **Database**: SQLite with SQLAlchemy 2.0+
- **AI Integration**: OpenRouter API for multiple models
- **Package Manager**: uv (ultra-fast Python package manager)

## 📦 Installation

### Prerequisites

This project uses [uv](https://docs.astral.sh/uv/) for Python dependency management. Install it first:

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Setup

```bash
# Clone the repository
git clone https://github.com/willem4130/queencontentagentv1.git
cd queencontentagentv1

# Backend setup
uv sync                              # Install Python dependencies
cp .env.example .env                 # Copy environment template
# Edit .env with your API keys

# Frontend setup
cd frontend
npm install                          # Install Node.js dependencies
cd ..
```

## 🏃‍♂️ Quick Start

### Backend Server (FastAPI)

```bash
# Start the backend API server
uv run uvicorn src.queen_content.main:app --host 0.0.0.0 --port 8004 --reload

# API will be available at: http://localhost:8004
# Interactive docs at: http://localhost:8004/docs
```

### Frontend Server (Next.js)

```bash
# Start the frontend development server
cd frontend
npm run dev

# Frontend will be available at: http://localhost:3000
```

## 🛠️ API Endpoints

### Agent Management
- `GET /api/v1/agents/` - List all agent configurations
- `POST /api/v1/agents/` - Create new agent
- `GET /api/v1/agents/{id}` - Get specific agent
- `PUT /api/v1/agents/{id}` - Update agent
- `DELETE /api/v1/agents/{id}` - Delete agent

### Tone of Voice
- `GET /api/v1/tones/` - List all tone configurations
- `POST /api/v1/tones/` - Create new tone
- `GET /api/v1/tones/{id}` - Get specific tone
- `PUT /api/v1/tones/{id}` - Update tone
- `DELETE /api/v1/tones/{id}` - Delete tone

### System Settings
- `GET /api/v1/settings/system` - Get system configuration
- `PUT /api/v1/settings/system` - Update system settings

## 🗄️ Database Models

### AgentConfiguration
- AI model settings and prompts
- Temperature, max tokens configuration
- Custom parameters and instructions

### ToneOfVoice
- Personality traits and formality levels
- Writing style guidelines
- Example outputs and do/don't lists

### SystemSettings
- OpenRouter API key management
- Default model preferences
- Rate limiting and caching settings

## 🧪 Testing

```bash
# Run the test suite
uv run pytest tests/ -v

# Run with coverage
uv run pytest --cov=src tests/

# Test specific endpoints
uv run pytest tests/test_api_endpoints.py -v
```

## 🛠️ Development

### Code Quality

```bash
# Format code
uv run ruff format .

# Lint code
uv run ruff check .

# Type checking
uv run mypy src/
```

### Database Management

```bash
# Create new migration
uv run alembic revision --autogenerate -m "Description"

# Apply migrations
uv run alembic upgrade head

# Check current revision
uv run alembic current
```

## 📝 Project Structure

```
queencontentagentv1/
├── src/queen_content/           # Backend source code
│   ├── api/routes/             # FastAPI route handlers
│   ├── models/                 # SQLAlchemy database models
│   ├── core/                   # Core functionality
│   └── main.py                 # FastAPI application
├── frontend/                   # Next.js frontend
│   ├── app/                    # App router pages
│   ├── components/             # Reusable components
│   └── lib/                    # Utilities and config
├── tests/                      # Test suite
├── migrations/                 # Database migrations
├── .env.example               # Environment template
└── pyproject.toml             # Python dependencies
```

## 🔧 Configuration

### Environment Variables (.env)

```bash
# Database
DATABASE_URL=sqlite:///./data/queen_content.db

# AI Provider
OPENROUTER_API_KEY=your-openrouter-key-here
DEFAULT_AI_MODEL=openai/gpt-4o-mini

# Security
SECRET_KEY=your-secret-key-here
```

### System Settings
- Configure API keys through the frontend
- Select default AI models
- Set rate limiting and caching preferences

## 🚀 Deployment

### Production Backend

```bash
# Install production dependencies
uv sync --no-dev

# Run with Gunicorn
uv run gunicorn src.queen_content.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Production Frontend

```bash
cd frontend
npm run build
npm start
```

## 📊 Features

- **Multi-Agent System**: Specialized agents for different content types
- **Tone Management**: Configurable personality traits and writing styles
- **AI Model Flexibility**: Support for multiple AI providers via OpenRouter
- **Real-time API**: FastAPI with async support for high performance
- **Type Safety**: Full TypeScript frontend and Python type hints
- **Modern Tooling**: uv, ruff, mypy for optimal developer experience

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run tests: `uv run pytest`
5. Run quality checks: `uv run ruff check . && uv run mypy src/`
6. Commit: `git commit -m "feat: add feature"`
7. Push and create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
