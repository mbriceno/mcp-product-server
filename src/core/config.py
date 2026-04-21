from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "High-Scale Product API"
    DATABASE_URL: str
    REDIS_URL: str
    CATEGORY_CACHE_TTL: int = 86400  # 24 hours
    SEARCH_CACHE_TTL: int = 600       # 10 minutes
    PRODUCT_CACHE_TTL: int = 600      # 10 minutes

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
