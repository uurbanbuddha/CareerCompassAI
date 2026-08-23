from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/careercompass"

    # AWS Credentials (for Bedrock)
    # These are automatically loaded from ~/.aws/credentials
    # No need to set explicitly if AWS CLI is configured

    # JWT
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days

    # Environment
    ENVIRONMENT: str = "development"

    # CORS
    FRONTEND_URL: str = "http://localhost:5173"
    ALLOWED_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]

    # Redis (optional)
    REDIS_URL: Optional[str] = None

    # App Config
    APP_NAME: str = "CareerCompass AI"
    API_VERSION: str = "v1"

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
