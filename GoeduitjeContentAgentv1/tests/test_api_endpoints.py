"""Comprehensive tests for all API endpoints in the Queen Content Agent system."""

import pytest
from httpx import AsyncClient
from src.queen_content.main import app


@pytest.mark.asyncio
class TestAgentConfigurationAPI:
    """Test suite for Agent Configuration endpoints."""

    async def test_get_all_agents(self, async_client: AsyncClient):
        """Test getting all agent configurations."""
        response = await async_client.get("/api/v1/agents/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_create_agent(self, async_client: AsyncClient):
        """Test creating a new agent configuration."""
        agent_data = {
            "name": "Test Agent",
            "agent_type": "content_writer",
            "system_prompt": "You are a helpful content writer.",
            "model": "gpt-4o",
            "temperature": 0.7,
            "max_tokens": 2000,
            "is_active": True,
        }
        response = await async_client.post("/api/v1/agents/", json=agent_data)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == agent_data["name"]
        assert data["agent_type"] == agent_data["agent_type"]
        assert "id" in data
        return data["id"]

    async def test_get_single_agent(self, async_client: AsyncClient):
        """Test getting a single agent by ID."""
        # First create an agent
        agent_id = await self.test_create_agent(async_client)

        # Then fetch it
        response = await async_client.get(f"/api/v1/agents/{agent_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == agent_id
        assert "name" in data

    async def test_update_agent(self, async_client: AsyncClient):
        """Test updating an agent configuration."""
        # First create an agent
        agent_id = await self.test_create_agent(async_client)

        # Update data
        update_data = {
            "name": "Updated Agent",
            "agent_type": "quality_checker",
            "system_prompt": "Updated prompt",
            "model": "gpt-4o-mini",
            "temperature": 0.5,
            "max_tokens": 1500,
            "is_active": False,
        }

        response = await async_client.put(
            f"/api/v1/agents/{agent_id}", json=update_data
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == update_data["name"]
        assert data["temperature"] == update_data["temperature"]

    async def test_delete_agent(self, async_client: AsyncClient):
        """Test deleting an agent."""
        # First create an agent
        agent_id = await self.test_create_agent(async_client)

        # Delete it
        response = await async_client.delete(f"/api/v1/agents/{agent_id}")
        assert response.status_code == 204

        # Verify it's deleted
        response = await async_client.get(f"/api/v1/agents/{agent_id}")
        assert response.status_code == 404

    async def test_toggle_agent_status(self, async_client: AsyncClient):
        """Test toggling agent active status."""
        # First create an agent
        agent_id = await self.test_create_agent(async_client)

        # Toggle status
        response = await async_client.post(f"/api/v1/agents/{agent_id}/toggle")
        assert response.status_code == 200
        data = response.json()
        assert data["is_active"] is False  # Should be toggled from True to False


@pytest.mark.asyncio
class TestToneOfVoiceAPI:
    """Test suite for Tone of Voice endpoints."""

    async def test_get_all_tones(self, async_client: AsyncClient):
        """Test getting all tone configurations."""
        response = await async_client.get("/api/v1/tones/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_create_tone(self, async_client: AsyncClient):
        """Test creating a new tone configuration."""
        tone_data = {
            "name": "Professional",
            "description": "Professional and formal tone",
            "prompt_template": "Write in a professional manner",
            "formality_level": "high",
            "energy_level": "moderate",
            "personality_traits": ["formal", "professional", "courteous"],
            "vocabulary_style": "advanced",
            "sentence_structure": "medium",
            "is_active": True,
        }
        response = await async_client.post("/api/v1/tones/", json=tone_data)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == tone_data["name"]
        assert "id" in data
        return data["id"]

    async def test_get_single_tone(self, async_client: AsyncClient):
        """Test getting a single tone by ID."""
        # First create a tone
        tone_id = await self.test_create_tone(async_client)

        # Then fetch it
        response = await async_client.get(f"/api/v1/tones/{tone_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == tone_id
        assert "name" in data

    async def test_update_tone(self, async_client: AsyncClient):
        """Test updating a tone configuration."""
        # First create a tone
        tone_id = await self.test_create_tone(async_client)

        # Update data
        update_data = {
            "name": "Casual",
            "description": "Casual and friendly tone",
            "prompt_template": "Write in a casual, friendly manner",
            "formality_level": "low",
            "energy_level": "high",
            "personality_traits": ["casual", "friendly", "approachable"],
            "vocabulary_style": "simple",
            "sentence_structure": "short",
            "is_active": True,
        }

        response = await async_client.put(f"/api/v1/tones/{tone_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == update_data["name"]

    async def test_delete_tone(self, async_client: AsyncClient):
        """Test deleting a tone."""
        # First create a tone
        tone_id = await self.test_create_tone(async_client)

        # Delete it
        response = await async_client.delete(f"/api/v1/tones/{tone_id}")
        assert response.status_code == 204

        # Verify it's deleted
        response = await async_client.get(f"/api/v1/tones/{tone_id}")
        assert response.status_code == 404

    async def test_toggle_tone_status(self, async_client: AsyncClient):
        """Test toggling tone active status."""
        # First create a tone
        tone_id = await self.test_create_tone(async_client)

        # Toggle status
        response = await async_client.post(f"/api/v1/tones/{tone_id}/toggle")
        assert response.status_code == 200
        data = response.json()
        assert data["is_active"] is False  # Should be toggled from True to False

    async def test_duplicate_tone(self, async_client: AsyncClient):
        """Test duplicating a tone."""
        # First create a tone
        tone_id = await self.test_create_tone(async_client)

        # Duplicate it
        response = await async_client.post(
            f"/api/v1/tones/{tone_id}/duplicate",
            params={"new_name": "Professional (Copy 1)"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Professional (Copy 1)"
        assert data["id"] != tone_id


@pytest.mark.asyncio
class TestSettingsAPI:
    """Test suite for Settings endpoints."""

    async def test_get_system_settings(self, async_client: AsyncClient):
        """Test getting system settings."""
        response = await async_client.get("/api/v1/settings/system")
        assert response.status_code == 200
        data = response.json()
        assert "openrouter_api_key_masked" in data
        assert "default_model" in data
        assert "rate_limit" in data

    async def test_update_system_settings(self, async_client: AsyncClient):
        """Test updating system settings."""
        settings_data = {
            "openrouter_api_key": "sk-test-key-12345",
            "default_model": "gpt-4o-mini",
            "rate_limit": 100,
            "cache_minutes": 60,
            "content_moderation": False,
            "session_timeout": 120,
            "auto_save": False,
        }

        response = await async_client.put("/api/v1/settings/system", json=settings_data)
        assert response.status_code == 200
        data = response.json()
        assert data["default_model"] == settings_data["default_model"]
        assert data["rate_limit"] == settings_data["rate_limit"]
        # Check that API key is masked
        assert data["openrouter_api_key_masked"].endswith("2345")
        assert "*" in data["openrouter_api_key_masked"]

    async def test_validate_api_key(self, async_client: AsyncClient):
        """Test API key validation."""
        # Test with invalid key (mock scenario)
        response = await async_client.post(
            "/api/v1/settings/system/validate-api-key",
            params={"api_key": "invalid-key"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "valid" in data
        # In test environment, this will likely fail unless mocked

    async def test_get_available_models(self, async_client: AsyncClient):
        """Test getting available models from OpenRouter."""
        # First set an API key
        settings_data = {
            "openrouter_api_key": "sk-test-key-12345",
            "default_model": "gpt-4o",
        }
        await async_client.put("/api/v1/settings/system", json=settings_data)

        # Try to get models (will fail without valid key in test)
        response = await async_client.get("/api/v1/settings/available-models")
        # Expect error without valid key
        if response.status_code == 200:
            data = response.json()
            assert "models" in data
        else:
            # Expected in test environment without valid key
            assert response.status_code in [400, 500]


@pytest.mark.asyncio
class TestIntegrationScenarios:
    """Test integration scenarios across multiple endpoints."""

    async def test_complete_agent_workflow(self, async_client: AsyncClient):
        """Test complete workflow of creating, updating, and using an agent."""
        # Create agent
        agent_data = {
            "name": "Content Generator",
            "agent_type": "content_writer",
            "system_prompt": "Generate engaging content",
            "model": "gpt-4o",
            "temperature": 0.8,
            "is_active": True,
        }
        response = await async_client.post("/api/v1/agents/", json=agent_data)
        assert response.status_code == 200
        agent_id = response.json()["id"]

        # Get all agents and verify it's there
        response = await async_client.get("/api/v1/agents/")
        agents = response.json()
        assert any(a["id"] == agent_id for a in agents)

        # Update the agent
        update_data = {
            "name": "Content Generator Updated",
            "description": "",
            "agent_type": "content_writer",
            "system_prompt": "Generate engaging content",
            "model": "gpt-4o",
            "temperature": 0.6,
            "max_tokens": 2000,
            "is_active": True,
        }
        response = await async_client.put(
            f"/api/v1/agents/{agent_id}", json=update_data
        )
        assert response.status_code == 200

        # Toggle status
        response = await async_client.post(f"/api/v1/agents/{agent_id}/toggle")
        assert response.status_code == 200

        # Clean up
        response = await async_client.delete(f"/api/v1/agents/{agent_id}")
        assert response.status_code == 204

    async def test_settings_and_model_selection(self, async_client: AsyncClient):
        """Test settings configuration and model selection workflow."""
        # Configure settings
        settings_data = {
            "openrouter_api_key": "sk-test-12345",
            "default_model": "claude-3-opus",
            "rate_limit": 50,
        }
        response = await async_client.put("/api/v1/settings/system", json=settings_data)
        assert response.status_code == 200

        # Get settings and verify
        response = await async_client.get("/api/v1/settings/system")
        assert response.status_code == 200
        data = response.json()
        assert data["default_model"] == "claude-3-opus"
        assert data["rate_limit"] == 50

    async def test_tone_and_agent_combination(self, async_client: AsyncClient):
        """Test creating and managing tones with agents."""
        # Create a tone
        tone_data = {
            "name": "Friendly",
            "description": "Friendly and approachable",
            "prompt_template": "Be friendly",
            "formality_level": "casual",
            "energy_level": "high",
            "is_active": True,
        }
        tone_response = await async_client.post("/api/v1/tones/", json=tone_data)
        assert tone_response.status_code == 200
        tone_id = tone_response.json()["id"]

        # Create an agent that might use this tone
        agent_data = {
            "name": "Friendly Writer",
            "agent_type": "content_writer",
            "system_prompt": f"Use tone ID {tone_id}",
            "model": "gpt-4o",
            "is_active": True,
        }
        agent_response = await async_client.post("/api/v1/agents/", json=agent_data)
        assert agent_response.status_code == 200
        agent_id = agent_response.json()["id"]

        # Clean up
        await async_client.delete(f"/api/v1/agents/{agent_id}")
        await async_client.delete(f"/api/v1/tones/{tone_id}")


# Fixtures for testing
@pytest.fixture
async def test_db():
    """Create a test database with in-memory SQLite."""
    from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
    from src.queen_content.models.base import Base

    # Create in-memory test database
    test_engine = create_async_engine("sqlite+aiosqlite:///:memory:")

    # Create all tables
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # Create session factory
    TestSessionLocal = async_sessionmaker(test_engine, expire_on_commit=False)

    yield TestSessionLocal

    # Cleanup
    await test_engine.dispose()


@pytest.fixture
async def async_client(test_db):
    """Create an async test client with test database."""
    from httpx import ASGITransport, AsyncClient
    from src.queen_content.core.database import get_db

    # Override the database dependency for testing
    async def override_get_db():
        async with test_db() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        yield client

    # Cleanup
    app.dependency_overrides.clear()
