from functools import lru_cache
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application
    environment: str = Field("development", description="Environment name")

    # API Configuration
    api_host: str = Field("0.0.0.0", description="API host")
    api_port: int = Field(8000, ge=1, le=65535, description="API port")
    api_prefix: str = Field("/api/v1", description="API prefix")

    # Database
    database_url: str = Field(
        "postgresql://user:password@localhost:5432/queen_content",
        description="Database connection URL",
    )
    database_pool_size: int = Field(5, ge=1, description="Database pool size")
    database_max_overflow: int = Field(10, ge=0, description="Max overflow connections")

    # Redis
    redis_url: str = Field(
        "redis://localhost:6379/0", description="Redis connection URL"
    )

    # ChromaDB
    chroma_host: str = Field("localhost", description="ChromaDB host")
    chroma_port: int = Field(8000, description="ChromaDB port")
    chroma_persist_path: Path = Field(
        default_factory=lambda: Path("./data/chroma"), description="ChromaDB persistence path"
    )

    # AI Providers
    openrouter_api_key: str | None = Field(
        None, description="OpenRouter API key (unified gateway)"
    )
    openai_api_key: str | None = Field(None, description="OpenAI API key (direct)")
    anthropic_api_key: str | None = Field(
        None, description="Anthropic API key (direct)"
    )
    default_ai_model: str = Field("openai/gpt-4o-mini", description="Default AI model")

    # Security
    secret_key: str = Field(
        "super_secret_key_change_in_production_at_least_32_chars_long",
        min_length=32,
        description="Secret key for encryption"
    )
    algorithm: str = Field("HS256", description="JWT algorithm")
    access_token_expire_minutes: int = Field(
        30, ge=1, description="Token expiry in minutes"
    )

    # Web Scraping
    user_agent: str = Field(
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        description="User agent for web scraping",
    )
    scraping_timeout: int = Field(30, ge=1, description="Scraping timeout in seconds")
    max_scraping_workers: int = Field(
        5, ge=1, le=20, description="Max concurrent scrapers"
    )

    # File Upload
    max_file_size_mb: int = Field(50, ge=1, le=500, description="Max file size in MB")
    allowed_file_types: str = Field(
        "csv,xlsx,xls,pdf,docx,doc,txt",
        description="Allowed file extensions (comma-separated)",
    )

    # Streamlit
    streamlit_port: int = Field(8501, ge=1, le=65535, description="Streamlit port")

    # Logging
    log_level: str = Field("INFO", description="Logging level")
    log_format: str = Field("json", description="Log format (json or plain)")

    @property
    def database_url_async(self) -> str:
        if "sqlite" in self.database_url:
            return self.database_url.replace("sqlite://", "sqlite+aiosqlite://")
        return self.database_url.replace("postgresql://", "postgresql+asyncpg://")

    @property
    def max_file_size_bytes(self) -> int:
        return self.max_file_size_mb * 1024 * 1024

    @property
    def allowed_file_types_list(self) -> list[str]:
        return [ext.strip() for ext in self.allowed_file_types.split(",")]

    @field_validator("openrouter_api_key", "openai_api_key", "anthropic_api_key")
    @classmethod
    def validate_api_keys(cls, v: str | None) -> str | None:
        if v and not v.startswith(("sk-", "sk-proj-", "sk-or-", "anthropic-")):
            raise ValueError("Invalid API key format")
        return v

    @field_validator("chroma_persist_path", mode="before")
    @classmethod
    def ensure_path(cls, v: str) -> Path:
        path = Path(v)
        path.mkdir(parents=True, exist_ok=True)
        return path

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]


settings = get_settings()
