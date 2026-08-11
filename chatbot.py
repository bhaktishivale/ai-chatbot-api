import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

KNOWLEDGE_FILE = Path(__file__).parent / "knowledge.txt"
model="llama-3.3-70b-versatile"


def load_knowledge() -> str:
    if not KNOWLEDGE_FILE.exists():
        return ""
    return KNOWLEDGE_FILE.read_text(encoding="utf-8").strip()


class Chatbot:
    def __init__(self) -> None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is not set. Add it to your .env file.")
        self.client = Groq(api_key=api_key)
        self.knowledge = load_knowledge()
        self.history: list[dict[str, str]] = []

    def _build_messages(self, user_message: str) -> list[dict[str, str]]:
        system_prompt = (
            "You are a helpful AI assistant. Use the following knowledge base "
            "when answering questions. If the answer is not in the knowledge base, "
            "say so briefly and answer from general knowledge.\n\n"
            f"Knowledge base:\n{self.knowledge}"
        )
        messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt}]
        messages.extend(self.history)
        messages.append({"role": "user", "content": user_message})
        return messages

    def chat(self, message: str) -> str:
        response = self.client.chat.completions.create(
            model=model,
            messages=self._build_messages(message),
            temperature=0.7,
            max_tokens=1024,
        )
        reply = response.choices[0].message.content or ""

        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": reply})

        return reply

    def get_history(self) -> list[dict[str, str]]:
        return self.history.copy()
