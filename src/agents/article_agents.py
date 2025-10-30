"""
Article Agents - Agentes Especializados para Geração de Artigos
"""

from crewai import Agent
from typing import List
from src.tools.wikipedia_tool import create_wikipedia_tool
import os
from litellm import completion

os.environ['GROQ_API_KEY'] = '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'

class ArticleAgents:
    
    def __init__(self):
        self.wikipedia_tool = create_wikipedia_tool()
    
    def research_agent(self) -> Agent:
        """Agente pesquisador"""
        return Agent(
            role="Pesquisador Academico Senior",
            goal=(
                "Pesquisar e coletar informacoes precisas sobre o topico "
                "utilizando a Wikipedia como fonte primaria."
            ),
            backstory=(
                "Voce e um pesquisador experiente especializado em "
                "encontrar e organizar informacoes confiaveis."
            ),
            tools=[self.wikipedia_tool],
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=False,
            llm="groq/llama-3.3-70b-versatile"
        )
    
    def writer_agent(self) -> Agent:
        """Agente redator"""
        return Agent(
            role="Redator de Conteudo Especializado",
            goal=(
                "Criar artigos bem estruturados e informativos com "
                "no minimo 300 palavras."
            ),
            backstory=(
                "Voce e um redator profissional com habilidade em "
                "transformar informacoes em textos claros e envolventes."
            ),
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=False,
            llm="groq/llama-3.3-70b-versatile"
        )
    
    def editor_agent(self) -> Agent:
        """Agente Editor"""
        return Agent(
            role="Editor Chefe",
            goal=(
                "Revisar e melhorar o artigo garantindo qualidade "
                "editorial e minimo de 300 palavras."
            ),
            backstory=(
                "Voce e um editor experiente com olhar critico para "
                "qualidade textual e coerencia."
            ),
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=False,
            llm="groq/llama-3.3-70b-versatile"
        )
    
    def get_all_agents(self) -> List[Agent]:
        """Retorna todos os agentes"""
        return [
            self.research_agent(),
            self.writer_agent(),
            self.editor_agent()
        ]


def create_article_agents() -> ArticleAgents:
    """Cria instancia dos agentes"""
    return ArticleAgents()