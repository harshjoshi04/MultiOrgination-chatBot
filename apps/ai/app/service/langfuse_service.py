from langfuse import Langfuse

from app.config import settings


class LangfuseService:

    def __init__(self):
        self.client = Langfuse(
            public_key=settings.LANGFUSE_PUBLIC_KEY,
            secret_key=settings.LANGFUSE_SECRET_KEY,
            host=settings.LANGFUSE_HOST,
        )

        self._cache: dict[str, str] = {}

    def get_prompt(self, name: str) -> str:

        if name in self._cache:
            return self._cache[name]

        prompt = self.client.get_prompt(name)

        prompt_text = prompt.compile()

        self._cache[name] = prompt_text

        print(f"Prompt: {prompt_text}")

        return prompt_text