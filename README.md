# 🤖 Sistema Multiagente para Geração de Artigos com CrewAI

Sistema inteligente de geração de artigos utilizando múltiplos agentes de IA que colaboram para pesquisar, escrever e revisar conteúdo de alta qualidade.

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Arquitetura do Sistema](#arquitetura-do-sistema)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Instalação](#instalação)
- [Configuração](#configuração)
- [Uso](#uso)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [API Endpoints](#api-endpoints)
- [Exemplos](#exemplos)

## 🎯 Visão Geral

Este sistema utiliza o framework CrewAI para orquestrar múltiplos agentes de IA especializados que trabalham em conjunto para criar artigos de alta qualidade. O sistema pesquisa informações na Wikipedia, estrutura o conteúdo e produz artigos completos com no mínimo 300 palavras.

### Agentes do Sistema

1. **Research Agent (Agente de Pesquisa)**
   - Pesquisa informações relevantes na Wikipedia
   - Coleta dados precisos e atualizados
   - Organiza informações por relevância

2. **Writer Agent (Agente Escritor)**
   - Cria conteúdo original e envolvente
   - Estrutura artigos com introdução, desenvolvimento e conclusão
   - Garante mínimo de 300 palavras

3. **Editor Agent (Agente Editor)**
   - Revisa qualidade do conteúdo
   - Verifica gramática e coerência
   - Melhora clareza e fluidez do texto

## 🏗️ Arquitetura do Sistema

```
┌─────────────────┐
│   API Request   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FastAPI Server │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│         CrewAI Orchestrator         │
│  ┌──────────────────────────────┐   │
│  │    Research Agent            │   │
│  │  (Wikipedia Tool)            │   │
│  └──────────────┬───────────────┘   │
│                 │                    │
│                 ▼                    │
│  ┌──────────────────────────────┐   │
│  │    Writer Agent              │   │
│  │  (Content Creation)          │   │
│  └──────────────┬───────────────┘   │
│                 │                    │
│                 ▼                    │
│  ┌──────────────────────────────┐   │
│  │    Editor Agent              │   │
│  │  (Quality Review)            │   │
│  └──────────────┬───────────────┘   │
└─────────────────┼───────────────────┘
                  │
                  ▼
         ┌────────────────┐
         │  Pydantic Model│
         │  (Validation)  │
         └────────┬───────┘
                  │
                  ▼
         ┌────────────────┐
         │  JSON Response │
         └────────────────┘
```

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **CrewAI** - Framework para orquestração de agentes
- **FastAPI** - API REST de alta performance
- **Pydantic** - Validação de dados
- **Wikipedia API** - Fonte de informações
- **Groq** - LLM gratuito
- **Uvicorn** - Servidor ASGI

## 📦 Instalação

### 1. Clone o Repositório

```bash
git clone https://github.com/seu-usuario/crewai-article-generator.git
cd crewai-article-generator
```

### 2. Crie um Ambiente Virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

## ⚙️ Configuração

### 1. Configure as Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
# API Keys
GROQ_API_KEY==sua_chave_groq_aqui

# Configurações do Sistema
ENVIRONMENT=development
LOG_LEVEL=INFO

# Configurações da API
API_HOST=0.0.0.0
API_PORT=8000
```

### 2. Obtenha sua API Key do Groq

1. Acesse [Groq](https://console.groq.com/keys)
2. Crie uma nova API Key (gratuita)
3. Copie e cole no arquivo `.env`

## 🚀 Uso

### Iniciando o Servidor

```bash
python main.py
```

O servidor estará disponível em `http://localhost:8000`

### Usando a API

#### 1. Via cURL

```bash
curl -X POST "http://localhost:8000/api/v1/generate-article" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Inteligência Artificial",
    "min_words": 300
  }'
```

#### 2. Via Python

```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/generate-article",
    json={
        "topic": "Inteligência Artificial",
        "min_words": 300
    }
)

article = response.json()
print(article["content"])
```

#### 3. Via Interface Swagger

Acesse `http://localhost:8000/docs` para testar a API interativamente.

## 📁 Estrutura do Projeto

```
crewai-article-generator/
│
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   └── article_agents.py      # Definição dos agentes
│   ├── tools/
│   │   ├── __init__.py
│   │   └── wikipedia_tool.py      # Tool customizada da Wikipedia
│   ├── crews/
│   │   ├── __init__.py
│   │   └── article_crew.py        # Orquestração da Crew
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py             # Modelos Pydantic
│   └── api/
│       ├── __init__.py
│       └── routes.py              # Endpoints da API
│
├── tests/
│   ├── __init__.py
│   └── test_article_generation.py # Testes unitários
│
├── config/
│   ├── __init__.py
│   └── settings.py                # Configurações
│
├── .env                           # Variáveis de ambiente
├── .env.example                   # Exemplo de variáveis
├── .gitignore                     # Arquivos ignorados
├── requirements.txt               # Dependências
├── main.py                        # Ponto de entrada
└── README.md                      # Este arquivo
```

## 🔌 API Endpoints

### POST /api/v1/generate-article

Gera um artigo sobre um tópico específico.

**Request Body:**

```json
{
  "topic": "string",
  "min_words": 300
}
```

**Response:**

```json
{
  "topic": "Inteligência Artificial",
  "title": "Inteligência Artificial: Transformando o Futuro",
  "content": "...",
  "word_count": 450,
  "sections": [
    {
      "heading": "Introdução",
      "content": "..."
    },
    {
      "heading": "História e Evolução",
      "content": "..."
    },
    {
      "heading": "Aplicações Atuais",
      "content": "..."
    },
    {
      "heading": "Conclusão",
      "content": "..."
    }
  ],
  "sources": [
    "https://pt.wikipedia.org/wiki/Intelig%C3%AAncia_artificial"
  ],
  "generated_at": "2025-10-29T10:30:00"
}
```

### GET /api/v1/health

Verifica o status da API.

**Response:**

```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

## 📝 Exemplos

### Exemplo 1: Artigo sobre Tecnologia

```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/generate-article",
    json={"topic": "Blockchain", "min_words": 400}
)

article = response.json()
print(f"Título: {article['title']}")
print(f"Palavras: {article['word_count']}")
print(f"\n{article['content']}")
```

### Exemplo 2: Artigo sobre Ciência

```bash
curl -X POST "http://localhost:8000/api/v1/generate-article" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Física Quântica",
    "min_words": 500
  }' | jq '.content'
```

## 🧪 Testes

Execute os testes com pytest:

```bash
pytest tests/ -v
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🙏 Agradecimentos

- [CrewAI](https://www.crewai.com/) pelo framework
- [Groq](https://console.groq.com/home) pela API gratuita
- [Wikipedia](https://www.wikipedia.org/) pela fonte de conhecimento