"""
Wikipedia Search Tool - Custom CrewAI Tool
Ferramenta personalizada para pesquisar informações na API da Wikipedia
"""

from crewai.tools import BaseTool
from typing import Type, Optional, List
from pydantic import BaseModel, Field
import wikipedia
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WikipediaSearchInput(BaseModel):
    """Schema de entrada para a ferramenta de pesquisa Wikipedia"""
    
    query: str = Field(
        ...,
        description="Termo ou tópico para pesquisar na Wikipedia. "
                   "Seja específico para melhores resultados."
    )
    language: str = Field(
        default="pt",
        description="Código do idioma (pt para português, en para inglês)"
    )
    sentences: int = Field(
        default=10,
        description="Número de sentenças do resumo a retornar (1-20)"
    )


class WikipediaSearchTool(BaseTool):
    """Ferramenta customizada para pesquisar informações na Wikipedia"""
    
    name: str = "Wikipedia Search"
    description: str = (
        "Pesquisa informações detalhadas na Wikipedia sobre qualquer tópico. "
        "Retorna resumos concisos e links para artigos completos. "
        "Use esta ferramenta quando precisar de informações factuais, "
        "contexto histórico, ou definições confiáveis sobre um assunto. "
        "Exemplos de uso: 'Inteligência Artificial', 'História do Brasil', "
        "'Albert Einstein'."
    )
    args_schema: Type[BaseModel] = WikipediaSearchInput
    
    def _run(
        self,
        query: str,
        language: str = "pt",
        sentences: int = 10
    ) -> str:

        try:
            # Configurar idioma da Wikipedia
            wikipedia.set_lang(language)
            logger.info(f"Pesquisando Wikipedia: '{query}' (idioma: {language})")
            
            # Buscar páginas relacionadas
            search_results = wikipedia.search(query, results=5)
            
            if not search_results:
                return (
                    f"❌ Nenhum resultado encontrado para '{query}'. "
                    f"Tente reformular a pesquisa ou usar termos mais específicos."
                )
            
            # Obter o primeiro resultado mais relevante
            page_title = search_results[0]
            
            try:
                # Buscar página completa
                page = wikipedia.page(page_title, auto_suggest=False)
                
                summary = wikipedia.summary(
                    page_title,
                    sentences=sentences,
                    auto_suggest=False
                )
                
                result = self._format_response(
                    title=page.title,
                    summary=summary,
                    url=page.url,
                    related_topics=search_results[1:4]
                )
                
                logger.info(f"✓ Artigo encontrado: {page.title}")
                return result
                
            except wikipedia.DisambiguationError as e:
                options = e.options[:5]
                return self._format_disambiguation(query, options)
                
            except wikipedia.PageError:
                return (
                    f"❌ Página '{page_title}' não encontrada. "
                    f"Resultados relacionados: {', '.join(search_results[1:4])}"
                )
                
        except Exception as e:
            logger.error(f"Erro na pesquisa Wikipedia: {str(e)}")
            return (
                f"⚠️ Erro ao pesquisar '{query}': {str(e)}. "
                f"Verifique a conexão com a internet e tente novamente."
            )
    
    def _format_response(
        self,
        title: str,
        summary: str,
        url: str,
        related_topics: List[str]
    ) -> str:
        response = f"""
📚 ARTIGO WIKIPEDIA ENCONTRADO
{'=' * 60}

📌 Título: {title}

📝 Resumo:
{summary}

🔗 Link: {url}

🔍 Tópicos Relacionados:
{self._format_list(related_topics)}

{'=' * 60}
"""
        return response.strip()
    
    def _format_disambiguation(self, query: str, options: List[str]) -> str:

        response = f"""
🔀 MÚLTIPLOS SIGNIFICADOS ENCONTRADOS
{'=' * 60}

O termo '{query}' pode se referir a:

{self._format_list(options)}

💡 Dica: Seja mais específico na pesquisa escolhendo um dos tópicos acima.
{'=' * 60}
"""
        return response.strip()
    
    def _format_list(self, items: List[str]) -> str:

        if not items:
            return "  • Nenhum"
        return "\n".join([f"  • {item}" for item in items])


def create_wikipedia_tool() -> WikipediaSearchTool:

    return WikipediaSearchTool()