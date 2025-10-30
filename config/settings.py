"""
Settings - Configurações da Aplicação
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Classe de configurações da aplicação"""
    
    # API Keys
    GOOGLE_API_KEY: Optional[str] = None
    
    # Configurações da API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    # Ambiente
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "INFO"
    
    # Wikipedia
    WIKIPEDIA_LANGUAGE: str = "pt"
    WIKIPEDIA_SENTENCES: int = 10
    
    # Artigos
    MIN_ARTICLE_WORDS: int = 300
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        os.makedirs("logs", exist_ok=True)


settings = Settings()


def get_settings() -> Settings:
    return settings