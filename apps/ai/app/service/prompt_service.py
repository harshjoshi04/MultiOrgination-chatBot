from app.service.langfuse_service import LangfuseService

class PromptService:
  
    def __init__(self):
        self.langfuse_service = LangfuseService()


    def get_chat_prompt(self) -> str:

        prompt = self.langfuse_service.get_prompt(
            "chat-system-prompt"
        )

        print(f"Prompt: {prompt}")
        return str(prompt)