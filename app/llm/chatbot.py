from app.llm.gemini_client import chat, count_tokens, to_gemini_contents
from app.llm.gemini_client import chat, chat_structured, count_tokens, to_gemini_contents
from app.schemas.chat import BotReply

def trim_history(messages: list[dict], max_messages: int) -> list[dict]:
    trimmed = messages[-max_messages:]
    while trimmed and trimmed[0]["role"] != "user":
        trimmed = trimmed[1:]
    return trimmed

class Chatbot:
    def __init__(self, system: str | None = None, temperature: float = 0.7, max_messages: int | None = None):
        self.system = system
        self.temperature = temperature
        self.max_messages = max_messages
        self.history: list[dict] = []

    def say(self, text: str) -> str | None:
        self.history.append({"role": "user", "content": text})
        to_send = trim_history(self.history, self.max_messages) if self.max_messages else self.history
        reply = chat(to_send, system=self.system, temperature=self.temperature)
        if reply is None:
            self.history.pop()
            return None
        self.history.append({"role": "assistant", "content": reply})
        return reply

    def token_count(self) -> int | None:
        return count_tokens(to_gemini_contents(self.history))

class StudyBuddy:
    def __init__(self, system: str, max_messages: int | None = 10):
        self.system = system
        self.max_messages = max_messages
        self.history: list[dict] = []

    def say(self, text: str) -> BotReply | None:
        self.history.append({"role": "user", "content": text})
        to_send = trim_history(self.history, self.max_messages) if self.max_messages else self.history
        reply = chat_structured(to_send, BotReply, system=self.system)
        if reply is None:
            self.history.pop()
            return None
        self.history.append({"role": "assistant", "content": reply.answer})
        return reply

    def reset(self) -> None:
        self.history = []

    def token_count(self) -> int | None:
        return count_tokens(to_gemini_contents(self.history))