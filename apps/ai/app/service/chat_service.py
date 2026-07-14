from langchain_core.messages import HumanMessage, SystemMessage

from app.config import settings
from app.service.llm_service import LLMService
from app.service.prompt_service import PromptService


class ChatService:

    def __init__(self):
        self.prompt_service = PromptService()
        self.llm_service = LLMService(settings)

    def chat(self, message: str) -> str:

        system_prompt = self.prompt_service.get_chat_prompt()

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=message),
        ]

        return self.llm_service.invoke(messages)