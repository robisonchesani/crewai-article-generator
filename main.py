"""
Main Application - Ponto de Entrada da API
Configura e inicia o servidor FastAPI
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from src.api.routes import router
from dotenv import load_dotenv
import uvicorn
import os
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Carregar variáveis de ambiente
load_dotenv()

# CRIAR DIRETÓRIO DE LOGS
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)
log_file = log_dir / "app.log"

# CONFIGURAR LOGGING COMPLETO
def setup_logging():
    """Configura o sistema de logging"""
    
    # Criar formatador
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler para arquivo (com rotação)
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=10485760,  # 10MB
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    
    # Handler para console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # Configurar logger raiz
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    
    # Remover handlers existentes
    root_logger.handlers.clear()
    
    # Adicionar novos handlers
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    
    return root_logger

# Configurar logging
logger = setup_logging()

# Testar logging
logger.info("=" * 60)
logger.info("Sistema de logging iniciado com sucesso!")
logger.info(f"Arquivo de log: {log_file.absolute()}")
logger.info("=" * 60)

# Criar aplicação FastAPI
app = FastAPI(
    title="CrewAI Article Generator",
    description=(
        "API REST para geração automatizada de artigos utilizando "
        "sistema multiagente com CrewAI. Os agentes colaboram para "
        "pesquisar, escrever e revisar conteúdo de alta qualidade."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(router)

# Rota raiz - redireciona para documentação
@app.get("/", include_in_schema=False)
async def root():
    """Redireciona para a documentação Swagger"""
    return RedirectResponse(url="/docs")

# Event handlers
@app.on_event("startup")
async def startup_event():
    """Executa na inicialização da aplicação"""
    logger.info("=" * 60)
    logger.info("🚀 INICIANDO CREWAI ARTICLE GENERATOR API")
    logger.info("=" * 60)
    
    # Verificar variáveis de ambiente
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        logger.warning("⚠️  GOOGLE_API_KEY NÃO ENCONTRADA!")
        logger.warning("Configure a chave no arquivo .env")
    else:
        logger.info(f"✓ GOOGLE_API_KEY configurada: {api_key[:20]}...")
    
    logger.info(f"✓ Ambiente: {os.getenv('ENVIRONMENT', 'development')}")
    logger.info(f"✓ Log Level: {os.getenv('LOG_LEVEL', 'INFO')}")
    logger.info("✓ FastAPI iniciado com sucesso")
    logger.info("=" * 60)

@app.on_event("shutdown")
async def shutdown_event():
    """Executa no encerramento da aplicação"""
    logger.info("=" * 60)
    logger.info("🛑 Encerrando CrewAI Article Generator API")
    logger.info("=" * 60)

# Função principal
def main():
    """Inicia o servidor uvicorn"""
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", "8000"))
    environment = os.getenv("ENVIRONMENT", "development")
    
    # Configurações baseadas no ambiente
    reload = environment == "development"
    
    logger.info(f"Servidor configurado para: {host}:{port}")
    logger.info(f"Modo: {environment}")
    logger.info(f"Auto-reload: {reload}")
    logger.info(f"Documentação: http://localhost:{port}/docs")
    logger.info("=" * 60)
    
    try:
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            reload=reload,
            log_level="info",
            access_log=True
        )
    except Exception as e:
        logger.error(f"Erro ao iniciar servidor: {str(e)}")
        raise

if __name__ == "__main__":
    main()