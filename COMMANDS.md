# ⚡ Cheatsheet de Comandos

Referência rápida de comandos úteis para o projeto.

## 📦 Setup e Instalação

```bash
# Clonar repositório
git clone https://github.com/seu-usuario/crewai-article-generator.git
cd crewai-article-generator

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Linux/Mac)
source venv/bin/activate

# Ativar ambiente (Windows)
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Atualizar dependências
pip install -r requirements.txt --upgrade

# Instalar dependências de dev
pip install pytest pytest-cov black flake8 mypy

# Desativar ambiente
deactivate
```

## ⚙️ Configuração

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar arquivo .env
nano .env          # Linux/Mac
notepad .env       # Windows

# Verificar variáveis de ambiente
cat .env           # Linux/Mac
type .env          # Windows

# Testar configuração
python -c "from config.settings import settings; print(settings.validate_configuration())"
```

## 🚀 Executar Aplicação

```bash
# Modo desenvolvimento (auto-reload)
python main.py

# Modo produção
uvicorn main:app --host 0.0.0.0 --port 8000

# Com Gunicorn (produção)
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

# Porta customizada
python main.py --port 8001

# Background
nohup python main.py &         # Linux/Mac
start /B python main.py        # Windows
```

## 🧪 Testes

```bash
# Executar todos os testes
pytest tests/ -v

# Testes específicos
pytest tests/test_article_generation.py -v

# Com coverage
pytest tests/ --cov=src --cov-report=html

# Ver coverage report
open htmlcov/index.html        # Mac
xdg-open htmlcov/index.html    # Linux
start htmlcov/index.html       # Windows

# Testes em modo watch
pytest-watch tests/

# Testes paralelos
pytest tests/ -n auto
```

## 🎨 Qualidade de Código

```bash
# Formatar código com Black
black src/ tests/

# Verificar formatação
black src/ tests/ --check

# Linting com flake8
flake8 src/ tests/

# Type checking com mypy
mypy src/

# Todos de uma vez
black src/ tests/ && flake8 src/ tests/ && mypy src/
```

## 📝 Logs

```bash
# Ver logs em tempo real
tail -f logs/app.log           # Linux/Mac
Get-Content logs/app.log -Tail 50 -Wait  # PowerShell

# Últimas 100 linhas
tail -n 100 logs/app.log

# Buscar erros
grep "ERROR" logs/app.log
grep "ERROR" logs/app.log | tail -20

# Limpar logs
> logs/app.log                 # Linux/Mac/PowerShell
echo. > logs/app.log           # Windows CMD
```

## 🌐 Requisições HTTP

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Gerar artigo simples
curl -X POST http://localhost:8000/api/v1/generate-article \
  -H "Content-Type: application/json" \
  -d '{"topic": "Python", "min_words": 300}'

# Gerar artigo em inglês
curl -X POST http://localhost:8000/api/v1/generate-article \
  -H "Content-Type: application/json" \
  -d '{"topic": "Machine Learning", "min_words": 400, "language": "en"}'

# Salvar resposta em arquivo
curl -X POST http://localhost:8000/api/v1/generate-article \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI", "min_words": 300}' \
  -o article.json

# Com timeout
curl -X POST http://localhost:8000/api/v1/generate-article \
  -H "Content-Type: application/json" \
  -d '{"topic": "Blockchain", "min_words": 500}' \
  --max-time 300
```

## 🐳 Docker

```bash
# Build imagem
docker build -t crewai-article-generator .

# Run container
docker run -d -p 8000:8000 \
  -e GROQ_API_KEY=sua_chave \
  --name article-gen \
  crewai-article-generator

# Ver logs do container
docker logs article-gen
docker logs -f article-gen     # Follow mode

# Parar container
docker stop article-gen

# Remover container
docker rm article-gen

# Remover imagem
docker rmi crewai-article-generator

# Docker Compose
docker-compose up -d           # Start
docker-compose down            # Stop
docker-compose logs -f         # Logs
docker-compose restart         # Restart
```

## 📊 Monitoramento

```bash
# Verificar se API está rodando
ps aux | grep python           # Linux/Mac
tasklist | findstr python      # Windows

# Portas em uso
lsof -i :8000                  # Linux/Mac
netstat -ano | findstr :8000   # Windows

# Uso de memória
ps aux | grep main.py          # Linux/Mac
tasklist | findstr main        # Windows

# Espaço em disco
df -h                          # Linux/Mac
dir                            # Windows

# CPU e memória em tempo real
top                            # Linux/Mac
htop                           # Linux (melhor)
Task Manager                   # Windows
```

## 🔄 Git

```bash
# Status
git status

# Adicionar arquivos
git add .
git add src/agents/article_agents.py

# Commit
git commit -m "feat: adiciona nova funcionalidade"

# Push
git push origin main

# Pull
git pull origin main

# Criar branch
git checkout -b feature/nova-feature

# Ver branches
git branch -a

# Trocar branch
git checkout main

# Merge
git merge feature/nova-feature

# Ver histórico
git log --oneline --graph

# Desfazer último commit (mantém alterações)
git reset --soft HEAD~1

# Desfazer alterações
git checkout -- arquivo.py
```

## 🗄️ Banco de Dados / Cache

```bash
# Redis (se configurado)
redis-cli ping
redis-cli flushall             # Limpar cache

# PostgreSQL (se configurado)
psql -U usuario -d database
\dt                            # Listar tabelas
\q                             # Sair
```

## 🧹 Limpeza

```bash
# Remover cache Python
find . -type d -name "__pycache__" -exec rm -r {} +
find . -type f -name "*.pyc" -delete

# Limpar logs
rm logs/*.log
> logs/app.log

# Limpar ambiente virtual
rm -rf venv/
deactivate

# Limpar cache do CrewAI
rm -rf .cache/
```

## 📦 Dependências

```bash
# Listar dependências instaladas
pip list

# Listar outdated
pip list --outdated

# Atualizar pacote específico
pip install --upgrade crewai

# Gerar requirements.txt
pip freeze > requirements.txt

# Instalar de requirements
pip install -r requirements.txt

# Verificar dependências
pip check
```

## 🔍 Debug

```bash
# Modo debug Python
python -m pdb main.py

# IPython para testes interativos
ipython
from src.crews.article_crew import create_article_crew
crew = create_article_crew()

# Executar com logs detalhados
LOG_LEVEL=DEBUG python main.py

# Profile de performance
python -m cProfile -o profile.stats main.py
```

## 📚 Documentação

```bash
# Ver docs da API
open http://localhost:8000/docs        # Mac
xdg-open http://localhost:8000/docs    # Linux
start http://localhost:8000/docs       # Windows

# ReDoc alternativo
open http://localhost:8000/redoc

# Ver OpenAPI schema
curl http://localhost:8000/openapi.json
```

## 🚀 Deploy

```bash
# Heroku
heroku login
heroku create app-name
git push heroku main
heroku open

# Railway
railway login
railway init
railway up

# Docker Hub
docker login
docker tag crewai-article-generator username/crewai-article-generator
docker push username/crewai-article-generator
```

## 💾 Backup

```bash
# Backup completo
tar -czf backup-$(date +%Y%m%d).tar.gz \
  src/ config/ tests/ *.py *.md requirements.txt

# Backup apenas código
git archive -o backup.zip HEAD

# Restaurar backup
tar -xzf backup-20250129.tar.gz
```

## 🔐 Segurança

```bash
# Verificar secrets expostos
git secrets --scan

# Verificar vulnerabilidades
pip-audit
safety check

# Atualizar pacotes com vulnerabilidades
pip install --upgrade pacote-vulneravel
```

## 📱 Scripts Úteis

```bash
# Executar exemplo
python example_usage.py

# Script de limpeza
./scripts/clean.sh             # Se existir

# Setup automático
./scripts/setup.sh             # Se existir

# Health check script
./scripts/health_check.sh      # Se existir
```

## 🎯 Aliases Úteis

Adicione ao seu `.bashrc` ou `.zshrc`:

```bash
# Aliases para o projeto
alias crewai-dev='cd ~/crewai-article-generator && source venv/bin/activate'
alias crewai-run='python main.py'
alias crewai-test='pytest tests/ -v'
alias crewai-logs='tail -f logs/app.log'
alias crewai-clean='find . -type d -name "__pycache__" -exec rm -r {} +'
```

---

**💡 Dica**: Salve este arquivo como favorito para referência rápida!