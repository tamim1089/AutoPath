from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # Jina Reader
    jina_api_key: str = ""

    # Telegram
    app_api_id: int = 0
    app_api_hash: str = ""
    telegram_phone: str = ""

    # GitHub
    github_token: str = ""

    # LLM Providers
    anthropic_api_key: str = ""
    openai_api_key: str = ""

    # Reddit
    reddit_client_id: str = ""
    reddit_client_secret: str = ""

    # DeepL (optional translation fallback)
    deepl_api_key: str = ""

    # Semantic Scholar
    semantic_scholar_api_key: str = ""

    # YouTube
    youtube_api_key: str = ""

    # Stack Overflow
    stack_app_key: str = ""

    # Pipeline
    default_llm_model: str = "claude-sonnet-4-20250514"
    log_level: str = "INFO"
    metrics_port: int = 9090
    cache_dir: str = "cache"

    @property
    def project_root(self) -> Path:
        return Path(__file__).resolve().parent.parent

    @property
    def cache_path(self) -> Path:
        return self.project_root / self.cache_dir

    @property
    def has_jina(self) -> bool:
        return bool(self.jina_api_key)

    @property
    def has_telegram(self) -> bool:
        return bool(self.app_api_id and self.app_api_hash)

    @property
    def has_github(self) -> bool:
        return bool(self.github_token)

    @property
    def has_llm(self) -> bool:
        return bool(self.anthropic_api_key or self.openai_api_key)


settings = Settings()
