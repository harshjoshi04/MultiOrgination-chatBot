from langchain_core.messages import BaseMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama


from app.config import Settings

class LLMService:

    def __init__(self, settings: Settings):
        self.settings = settings

        self.model: BaseChatModel = ChatOllama(
            model=settings.OLLAMA_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                MessagesPlaceholder(variable_name="messages"),
            ]
        )

        self.parser = StrOutputParser()

        self.chain = self.prompt | self.model | self.parser


    def invoke(self, messages: list[BaseMessage]) -> str:
        return self.chain.invoke({"messages": messages})