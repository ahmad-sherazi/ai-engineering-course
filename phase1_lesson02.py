from app.core.log_setup import setup_logging
from app.llm.gemini_client import count_tokens
from app.llm.chatbot import Chatbot


def show_token_counts() -> None:
    texts = {
        "English": "Hello, how are you today?",
        "Roman Urdu": "Aap kaise hain aaj?",
        "Urdu script": "آپ آج کیسے ہیں؟",
        "Code": "def add(a, b): return a + b",
    }
    for label, text in texts.items():
        print(f"{label}: {count_tokens(text)} tokens, {len(text)} harf")


def chat_demo() -> None:
    bot = Chatbot(system="Tum ek dosti bhara assistant ho. Jawab sirf 1-2 line mein do.")
    for line in ["Mera naam Ahmad hai.", "Mujhe cricket pasand hai.", "Mera naam aur meri pasand kya hai?"]:
        print("Tum:", line)
        print("Bot:", bot.say(line))
        print("History ke tokens:", bot.token_count())


def forgetting_demo() -> None:
    bot = Chatbot(max_messages=2)
    for line in ["Mera naam Ahmad hai.", "Mujhe cricket pasand hai.", "Mera naam kya hai?"]:
        print("Tum:", line)
        print("Bot:", bot.say(line))


def main() -> None:
    setup_logging()
    print("--- 1. Tokens ---")
    show_token_counts()
    print("--- 2. Asli chat ---")
    chat_demo()
    print("--- 3. Bhoolne wala bot (max_messages=2) ---")
    forgetting_demo()


if __name__ == "__main__":
    main()