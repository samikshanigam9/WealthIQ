from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application
    APP_NAME: str = "WealthIQ"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # LLM
    LLM_API_KEY: str = ""
    LLM_MODEL: str = ""
    LLM_BASE_URL: str = ""

    # Search
    SEARCH_API_KEY: str = ""

    # Database
    DATABASE_URL: str = ""

    # Agent execution
    MAX_EVENT_COST_USD: float = 2.0
    MAX_FOLLOW_UP_DEPTH: int = 2
    MAX_SOURCES_PER_EVENT: int = 10
    MAX_RETRIES: int = 2
    REQUEST_TIMEOUT_SECONDS: int = 60

    # Cache
    CACHE_ENABLED: bool = True
    CACHE_TTL_HOURS: int = 24


    LLM_INPUT_COST_PER_MILLION: float = -1.0
    LLM_OUTPUT_COST_PER_MILLION: float = -1.0
    SEARCH_COST_PER_REQUEST: float = -1.0
    LIVE_RESEARCH_ENABLED: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()