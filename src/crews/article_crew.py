from crewai import Crew, Task, Process
from src.agents.article_agents import create_article_agents
from src.models.schemas import ArticleResponse, ArticleSection
from typing import Dict, Any
import re
from datetime import datetime
import logging
import time
from litellm import RateLimitError

logger = logging.getLogger(__name__)


class ArticleCrew:

    def __init__(self):
        self.agents = create_article_agents()
        self.crew = None
    
    def create_tasks(self, topic: str, min_words: int, language: str) -> list:

        research_task = Task(
            description=(
                f"Pesquise informações abrangentes sobre '{topic}' na Wikipedia "
                f"no idioma '{language}'. Sua pesquisa deve incluir:\n\n"
                f"1. DEFINIÇÃO: O que é {topic}? Conceito básico e explicação clara\n"
                f"2. CONTEXTO HISTÓRICO: Origem, evolução e marcos importantes\n"
                f"3. ASPECTOS PRINCIPAIS: Características fundamentais\n"
                f"4. APLICAÇÕES: Relevância prática e impacto atual\n"
                f"5. PERSPECTIVAS: Questões atuais e futuro\n\n"
                f"Organize os dados de forma LÓGICA e ESTRUTURADA."
            ),
            agent=self.agents.research_agent(),
            expected_output=(
                "Relatório de pesquisa estruturado com definição, "
                "contexto histórico, aspectos principais e URL da Wikipedia."
            )
        )
        
        writer_task = Task(
            description=(
                f"Escreva um artigo completo sobre '{topic}' com "
                f"NO MÍNIMO {min_words} palavras.\n\n"
                f"ESTRUTURA:\n"
                f"1. TÍTULO: Criativo e informativo\n"
                f"2. INTRODUÇÃO: 80-120 palavras\n"
                f"3. DESENVOLVIMENTO: 2-3 seções de 100-150 palavras cada\n"
                f"4. CONCLUSÃO: 60-100 palavras\n\n"
                f"Use linguagem clara e profissional.\n"
                f"IMPORTANTE: Mínimo {min_words} palavras!"
            ),
            agent=self.agents.writer_agent(),
            expected_output=(
                f"Artigo completo com título, introdução, "
                f"desenvolvimento e conclusão. Mínimo {min_words} palavras."
            ),
            context=[research_task]
        )
        
        editor_task = Task(
            description=(
                f"Revise o artigo sobre '{topic}' garantindo:\n\n"
                f"1. Gramática e ortografia perfeitas\n"
                f"2. Coerência e fluidez textual\n"
                f"3. Estrutura clara com seções definidas\n"
                f"4. Mínimo de {min_words} palavras\n\n"
                f"Corrija TODOS os erros. Se tiver menos de {min_words} "
                f"palavras, EXPANDA o conteúdo."
            ),
            agent=self.agents.editor_agent(),
            expected_output=(
                f"Artigo finalizado, revisado e polido com "
                f"no mínimo {min_words} palavras."
            ),
            context=[writer_task]
        )
        
        return [research_task, writer_task, editor_task]
    
    def generate_article(
        self,
        topic: str,
        min_words: int = 300,
        language: str = "pt"
    ) -> Dict[str, Any]:

        try:
            logger.info(f"Iniciando geração de artigo sobre: {topic}")
            
            tasks = self.create_tasks(topic, min_words, language)

            total_prompt_length = sum(len(t.description) for t in tasks)
            estimated_prompt_tokens = total_prompt_length // 4

            safe_output_tokens = max(1000, min(8192 - estimated_prompt_tokens, 4096))

            logger.info(
                f"Prompt estimado: {estimated_prompt_tokens} tokens | "
                f"max_tokens ajustado: {safe_output_tokens}"
            )
            
            self.crew = Crew(
                agents=[
                    self.agents.research_agent(),
                    self.agents.writer_agent(),
                    self.agents.editor_agent()
                ],
                tasks=tasks,
                process=Process.sequential,
                verbose=True,
                memory=True,
                max_tokens=safe_output_tokens
            )
            
            logger.info("Executando Crew com controle de tokens...")
            result = self.crew.kickoff(inputs={"topic": topic, "language": language})

            if not result:
                logger.warning("Resultado vazio. Tentando novamente após 10s...")
                time.sleep(10)
                result = self.crew.kickoff(inputs={"topic": topic, "language": language})

            article_data = self._process_result(result, topic)
            logger.info(f"Artigo gerado! ({article_data['word_count']} palavras)")

            return article_data
        
        except RateLimitError as e:
            logger.warning(f"Rate limit detectado: {e}. Aguardando 30s e tentando novamente...")
            time.sleep(30)
            return self.generate_article(topic, min_words, language)
        
        except Exception as e:
            logger.error(f"Erro ao gerar artigo: {str(e)}")
            raise
    
    def _process_result(self, result: Any, topic: str) -> Dict[str, Any]:

        if hasattr(result, 'raw'):
            content = result.raw
        elif isinstance(result, str):
            content = result
        else:
            content = str(result)
        
        title = self._extract_title(content, topic)
        
        cleaned_content = self._clean_content(content)
        
        word_count = len(cleaned_content.split())
        
        sections = self._extract_sections(cleaned_content)
        
        sources = self._extract_wikipedia_urls(content)
        
        return {
            "topic": topic,
            "title": title,
            "content": cleaned_content,
            "word_count": word_count,
            "sections": sections,
            "sources": sources if sources else [],
            "generated_at": datetime.now()
        }
    
    def _extract_title(self, content: str, fallback: str) -> str:
        lines = content.split('\n')
        for line in lines[:10]:
            line = line.strip()
            if line and len(line) > 10 and len(line) < 200:
                line = re.sub(r'^[#*\-=]+\s*', '', line)
                line = re.sub(r'\s*[#*\-=]+$', '', line)
                if line and not line.endswith(':'):
                    return line
        
        return f"{fallback}: Uma Análise Completa"
    
    def _clean_content(self, content: str) -> str:
        content = re.sub(r'#{1,6}\s+', '', content)
        content = re.sub(r'\*{2,}', '', content)
        content = re.sub(r'\n{3,}', '\n\n', content)
        content = re.sub(r' {2,}', ' ', content)
        return content.strip()
    
    def _extract_sections(self, content: str) -> list:
        sections = []
        
        paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
        
        if len(paragraphs) >= 3:
            sections = [
                {"heading": "Introdução", "content": paragraphs[0][:500]},
                {"heading": "Desenvolvimento", "content": paragraphs[1][:500]},
                {"heading": "Conclusão", "content": paragraphs[-1][:500]}
            ]
        elif len(paragraphs) > 0:
            sections = [
                {"heading": "Conteúdo", "content": p[:500]}
                for p in paragraphs[:3]
            ]
        else:
            sections = [
                {"heading": "Artigo", "content": content[:500]}
            ]
        
        return sections
    
    def _extract_wikipedia_urls(self, content: str) -> list:
        urls = re.findall(
            r'https?://[a-z]{2}\.wikipedia\.org/wiki/[^\s\)]+',
            content
        )
        return list(set(urls))


def create_article_crew() -> ArticleCrew:
    return ArticleCrew()