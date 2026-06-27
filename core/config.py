from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:password@localhost:5433/wordWiz"

    class Config:
            env_file = ".env"
    
settings = Settings()