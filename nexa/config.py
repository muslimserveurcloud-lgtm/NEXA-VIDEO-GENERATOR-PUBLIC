from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "NEXA VIDEO GENERATOR"
    owner_name: str = "Muslim Black Hats"
    environment: str = "production"
    port: int = 8000
    telegram_bot_token: str = ""
    admin_id: int = 0
    database_url: str = "sqlite+aiosqlite:///./data/nexa.db"
    agnes_api_base_url: str = "https://apihub.agnes-ai.com/v1"
    default_video_model: str = "agnes-video-2.5-flash"
    log_level: str = "INFO"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
