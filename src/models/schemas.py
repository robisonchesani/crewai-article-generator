"""
Pydantic Models - Schemas de Validação de Dados

"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime
from enum import Enum


class ArticleSection(BaseModel):
    """Representa uma seção do artigo"""
    
    heading: str = Field(
        ...,
        description="Título da seção",
        min_length=3,
        max_length=200
    )
    content: str = Field(
        ...,
        description="Conteúdo da seção",
        min_length=50
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "heading": "Introdução",
                "content": "Este artigo explora os fundamentos da inteligência artificial..."
            }
        }


class ArticleRequest(BaseModel):
    """Schema para requisição de geração de artigo"""
    
    topic: str = Field(
        ...,
        description="Tópico ou assunto do artigo",
        min_length=3,
        max_length=200,
        examples=["Inteligência Artificial", "Mudanças Climáticas"]
    )
    min_words: int = Field(
        default=300,
        description="Número mínimo de palavras no artigo",
        ge=100,
        le=2000
    )
    language: str = Field(
        default="pt",
        description="Idioma do artigo (pt, en, es, etc.)",
        pattern="^[a-z]{2}$"
    )
    
    @validator('topic')
    def validate_topic(cls, v):
        v = " ".join(v.split())
        
        if v.replace(" ", "").isdigit():
            raise ValueError("Tópico não pode conter apenas números")
        
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Inteligência Artificial",
                "min_words": 300,
                "language": "pt"
            }
        }


class ArticleResponse(BaseModel):
    """Schema para resposta de artigo gerado"""
    
    topic: str = Field(
        ...,
        description="Tópico do artigo"
    )
    title: str = Field(
        ...,
        description="Título principal do artigo",
        min_length=10
    )
    content: str = Field(
        ...,
        description="Conteúdo completo do artigo",
        min_length=300
    )
    word_count: int = Field(
        ...,
        description="Número total de palavras",
        ge=100
    )
    sections: List[ArticleSection] = Field(
        ...,
        description="Seções estruturadas do artigo",
        min_length=3
    )
    sources: List[str] = Field(
        default=[],
        description="Lista de fontes consultadas (URLs da Wikipedia)"
    )
    generated_at: datetime = Field(
        default_factory=datetime.now,
        description="Data e hora de geração"
    )
    
    @validator('word_count', always=True)
    def validate_word_count(cls, v, values):
        """Valida se a contagem de palavras está correta"""
        if 'content' in values:
            actual_count = len(values['content'].split())
            if abs(actual_count - v) > 50:  # Tolerância de 50 palavras
                return actual_count
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "Inteligência Artificial",
                "title": "Inteligência Artificial: Revolucionando o Futuro",
                "content": "A inteligência artificial (IA) representa...",
                "word_count": 450,
                "sections": [
                    {
                        "heading": "Introdução",
                        "content": "A inteligência artificial..."
                    }
                ],
                "sources": [
                    "https://pt.wikipedia.org/wiki/Intelig%C3%AAncia_artificial"
                ],
                "generated_at": "2025-10-29T10:30:00"
            }
        }


class HealthCheck(BaseModel):
    """Schema para verificação de saúde da API"""
    
    status: str = Field(
        ...,
        description="Status da API"
    )
    version: str = Field(
        ...,
        description="Versão da API"
    )
    timestamp: datetime = Field(
        default_factory=datetime.now,
        description="Timestamp da verificação"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "version": "1.0.0",
                "timestamp": "2025-10-29T10:30:00"
            }
        }


class ErrorResponse(BaseModel):
    """Schema para respostas de erro"""
    
    error: str = Field(
        ...,
        description="Tipo do erro"
    )
    message: str = Field(
        ...,
        description="Mensagem de erro detalhada"
    )
    details: Optional[dict] = Field(
        default=None,
        description="Detalhes adicionais do erro"
    )
    timestamp: datetime = Field(
        default_factory=datetime.now,
        description="Timestamp do erro"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "error": "ValidationError",
                "message": "Tópico inválido fornecido",
                "details": {
                    "field": "topic",
                    "issue": "Mínimo 3 caracteres necessários"
                },
                "timestamp": "2025-10-29T10:30:00"
            }
        }