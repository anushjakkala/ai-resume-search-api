from langchain_groq import ChatGroq

from app.core.config import settings
from app.core.logger import logger

from app.models.search_intent import SearchIntent
from app.prompts.search_prompt import SEARCH_INTENT_PROMPT


class LLMParserService:

    def __init__(self):

        self.llm = ChatGroq(
            model=settings.MODEL_NAME,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

        self.structured_llm = (
            self.llm.with_structured_output(
                SearchIntent
            )
        )

    def parse(
        self,
        query: str
    ) -> SearchIntent:

        try:

            prompt = (
                SEARCH_INTENT_PROMPT.format(
                    query=query
                )
            )

            return (
                self.structured_llm.invoke(
                    prompt
                )
            )

        except Exception as exc:

            logger.exception(
                f"LLM parsing failed: {exc}"
            )

            return SearchIntent()


llm_parser_service = (
    LLMParserService()
)