"""
API Routes - Endpoints FastAPI

"""

from fastapi import APIRouter, HTTPException, status
from src.models.schemas import (
    ArticleRequest,
    ArticleResponse,
    HealthCheck
)
from src.crews.article_crew import create_article_crew
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["articles"])


@router.get(
    "/health",
    response_model=HealthCheck,
    summary="Health Check"
)
async def health_check():
    """Verifica o status e saúde da API"""
    return HealthCheck(
        status="healthy",
        version="1.0.0",
        timestamp=datetime.now()
    )


@router.post(
    "/generate-article",
    response_model=ArticleResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Gerar Artigo"
)
async def generate_article(request: ArticleRequest) -> ArticleResponse:
    """Gera um artigo completo sobre o tópico"""
    try:
        logger.info(f"Nova requisição de artigo: {request.topic}")
        
        # Criar e executar crew
        crew = create_article_crew()
        
        logger.info("Iniciando geração do artigo...")
        result = crew.generate_article(
            topic=request.topic,
            min_words=request.min_words,
            language=request.language
        )
        
        # Criar resposta
        article_response = ArticleResponse(**result)
        
        logger.info(
            f"Artigo gerado com sucesso: {article_response.word_count} palavras"
        )
        
        return article_response
        
    except Exception as e:
        logger.error(f"Erro ao gerar artigo: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "error": "InternalServerError",
                "message": "Erro ao processar requisição. Tente novamente.",
                "timestamp": datetime.now().isoformat()
            }
        )