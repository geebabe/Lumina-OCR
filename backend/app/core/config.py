import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Structify AI"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost/structify")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "/uploads")
    
    # OCR Settings
    GLM_OCR_API_URL: str = os.getenv("GLM_OCR_API_URL", "")
    GLM_OCR_API_KEY: str = os.getenv("GLM_OCR_API_KEY", "")

    class Config:
        env_file = ".env"

settings = Settings()
