import pytest
from pydantic import ValidationError

from app.llm.chatbot import StudyBuddy, trim_history
from app.schemas.chat import BotReply


def make_messages(n: int) -> list[dict]:
    roles = ["user", "assistant"]
    return [{"role": roles[i % 2], "content": f"msg {i}"} for i in range(n)]


def test_botreply_valid():
    json_text = '{"answer": "ok", "topic": "RAG", "confidence": "high", "follow_up": "aur?"}'
    reply = BotReply.model_validate_json(json_text)
    assert reply.topic == "RAG"
    assert reply.confidence.value == "high"


def test_botreply_bad_confidence():
    json_text = '{"answer": "ok", "topic": "RAG", "confidence": "pakka", "follow_up": "aur?"}'
    with pytest.raises(ValidationError):
        BotReply.model_validate_json(json_text)


def test_trim_history_starts_with_user():
    trimmed = trim_history(make_messages(6), 3)
    assert trimmed[0]["role"] == "user"
    assert len(trimmed) == 2


def test_trim_history_short_list():
    messages = make_messages(1)
    assert trim_history(messages, 5) == messages


def test_studybuddy_keeps_history(monkeypatch):
    fake = BotReply(answer="ok", topic="test", confidence="high", follow_up="?")
    monkeypatch.setattr("app.llm.chatbot.chat_structured", lambda *a, **k: fake)
    bot = StudyBuddy("sys")
    bot.say("salam")
    assert len(bot.history) == 2


def test_studybuddy_failed_call_removes_message(monkeypatch):
    monkeypatch.setattr("app.llm.chatbot.chat_structured", lambda *a, **k: None)
    bot = StudyBuddy("sys")
    assert bot.say("salam") is None
    assert bot.history == []