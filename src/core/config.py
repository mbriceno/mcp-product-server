from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "High-Scale Product API"
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/product_db"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Cache TTLs
    CATEGORY_CACHE_TTL: int = 3600  # 1 hour
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
