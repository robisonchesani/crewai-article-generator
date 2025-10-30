# Guia de Deployment

Este guia mostra como fazer deploy do CrewAI Article Generator em diferentes plataformas.

## 📋 Índice

- [Docker](#docker)
- [Heroku](#heroku)
- [Railway](#railway)
- [DigitalOcean](#digitalocean)
- [AWS](#aws)
- [GROQ Cloud](#GROQ-cloud)

## 🐳 Docker

### Dockerfile

Crie um arquivo `Dockerfile` na raiz do projeto:

```dockerfile
FROM python:3.10-slim

# Configurar diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código da aplicação
COPY . .

# Criar diretórios necessários
RUN mkdir -p logs .cache

# Expor porta
EXPOSE 8000

# Comando para iniciar a aplicação
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - GROQ_API_KEY=${GROQ_API_KEY}
      - ENVIRONMENT=production
      - LOG_LEVEL=INFO
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

### Build e Run

```bash
# Build da imagem
docker build -t crewai-article-generator .

# Run do container
docker run -d \
  -p 8000:8000 \
  -e GROQ_API_KEY=sua_chave \
  --name article-generator \
  crewai-article-generator

# Com docker-compose
docker-compose up -d
```

## 🔷 Heroku

### Preparação

```bash
# Instalar Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Criar app
heroku create seu-app-name
```

### Procfile

Crie um arquivo `Procfile`:

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### runtime.txt

```
python-3.10.0
```

### Deploy

```bash
# Adicionar remote
heroku git:remote -a seu-app-name

# Configurar variáveis
heroku config:set GROQ_API_KEY=sua_chave
heroku config:set ENVIRONMENT=production

# Deploy
git push heroku main

# Abrir app
heroku open
```

## 🚂 Railway

### Preparação

1. Acesse [Railway.app](https://railway.app/)
2. Faça login com GitHub
3. Clique em "New Project"
4. Selecione "Deploy from GitHub repo"

### railway.json

Crie um arquivo `railway.json`:

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

### Configurar Variáveis

No dashboard do Railway:
1. Vá em "Variables"
2. Adicione:
   - `GROQ_API_KEY`
   - `ENVIRONMENT=production`
   - `PORT=8000`

## 🌊 DigitalOcean

### App Platform

1. Acesse [DigitalOcean](https://cloud.digitalocean.com/)
2. Clique em "Create" → "Apps"
3. Conecte seu repositório GitHub
4. Configure:

```yaml
name: crewai-article-generator
services:
- name: api
  github:
    repo: seu-usuario/crewai-article-generator
    branch: main
  run_command: uvicorn main:app --host 0.0.0.0 --port 8000
  envs:
  - key: GROQ_API_KEY
    value: sua_chave
  - key: ENVIRONMENT
    value: production
  http_port: 8000
  instance_count: 1
  instance_size_slug: basic-xxs
```

## ☁️ AWS

### Elastic Beanstalk

#### .ebextensions/python.config

```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: main:app
  aws:elasticbeanstalk:application:environment:
    GROQ_API_KEY: sua_chave
    ENVIRONMENT: production
```

#### Deploy

```bash
# Instalar EB CLI
pip install awsebcli

# Inicializar
eb init -p python-3.10 crewai-article-generator

# Criar ambiente
eb create production

# Deploy
eb deploy

# Abrir app
eb open
```

### Lambda + API Gateway

Para deployment serverless, use [Mangum](https://mangum.io/):

```python
# lambda_handler.py
from mangum import Mangum
from main import app

handler = Mangum(app)
```

## 🔷 GROQ Cloud

### Cloud Run

#### Preparação

```bash
# Instalar gcloud CLI
# https://cloud.GROQ.com/sdk/docs/install

# Autenticar
gcloud auth login

# Configurar projeto
gcloud config set project seu-projeto-id
```

#### Deploy

```bash
# Build e push para Container Registry
gcloud builds submit --tag gcr.io/seu-projeto-id/article-generator

# Deploy no Cloud Run
gcloud run deploy article-generator \
  --image gcr.io/seu-projeto-id/article-generator \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GROQ_API_KEY=sua_chave,ENVIRONMENT=production
```

### App Engine

#### app.yaml

```yaml
runtime: python310

instance_class: F2

env_variables:
  GROQ_API_KEY: "sua_chave"
  ENVIRONMENT: "production"

handlers:
- url: /.*
  script: auto
```

#### Deploy

```bash
gcloud app deploy
```

## 🔒 Segurança em Produção

### Variáveis de Ambiente

**NUNCA** commite API keys! Use:

- Variáveis de ambiente
- Secrets managers (AWS Secrets Manager, GCP Secret Manager)
- Serviços de configuração (Vault, Consul)

### HTTPS

Sempre use HTTPS em produção:

```python
# main.py
from fastapi import FastAPI
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

app = FastAPI()

if os.getenv("ENVIRONMENT") == "production":
    app.add_middleware(HTTPSRedirectMiddleware)
```

### Rate Limiting

Adicione rate limiting:

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@router.post("/generate-article")
@limiter.limit("10/minute")
async def generate_article(request: Request, ...):
    ...
```

### CORS em Produção

```python
# Substituir allow_origins=["*"] por:
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://seusite.com",
        "https://www.seusite.com"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

## 📊 Monitoramento

### Logs

```python
# Configure logging estruturado
import logging
import json

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
        }
        return json.dumps(log_data)
```

### Health Checks

```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(),
        "version": "1.0.0"
    }
```

### Métricas

Use Prometheus ou similar:

```python
from prometheus_client import Counter, Histogram
import time

articles_generated = Counter(
    'articles_generated_total',
    'Total de artigos gerados'
)

generation_time = Histogram(
    'article_generation_seconds',
    'Tempo de geração de artigos'
)

@router.post("/generate-article")
async def generate_article(...):
    start_time = time.time()
    
    # ... gerar artigo ...
    
    articles_generated.inc()
    generation_time.observe(time.time() - start_time)
```

## 🔄 CI/CD

### GitHub Actions

Crie `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.10
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest
    
    - name: Run tests
      run: pytest tests/

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{secrets.HEROKU_API_KEY}}
        heroku_app_name: "seu-app-name"
        heroku_email: "seu@email.com"
```

## 🎯 Performance

### Gunicorn Workers

Para melhor performance em produção:

```bash
# Instalar gunicorn
pip install gunicorn

# Comando de start
gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 300
```

### Caching

Implemente caching Redis:

```python
import redis
from functools import wraps

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cache_result(expire=3600):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            cached = redis_client.get(key)
            
            if cached:
                return json.loads(cached)
            
            result = await func(*args, **kwargs)
            redis_client.setex(key, expire, json.dumps(result))
            
            return result
        return wrapper
    return decorator
```

## 📝 Checklist de Deploy

- [ ] Testes passando
- [ ] Variáveis de ambiente configuradas
- [ ] HTTPS habilitado
- [ ] CORS configurado corretamente
- [ ] Rate limiting implementado
- [ ] Logs configurados
- [ ] Health checks funcionando
- [ ] Monitoramento ativo
- [ ] Backups configurados
- [ ] Documentação atualizada

---

**Pronto para produção**