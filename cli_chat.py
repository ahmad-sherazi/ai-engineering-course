from app.core.log_setup import setup_logging
from app.llm.chatbot import StudyBuddy
from app.prompts.templates import STUDY_BUDDY_SYSTEM


def print_reply(reply) -> None:
    # TODO 1: jawab khoobsurat tareeqe se print karo
    # answer, phir "[topic: ... | yaqeen: ...]", phir "Agla sawal: ..."
    print(f"Answer: {reply.answer}")
    print(f"[Topic: {reply.topic} | Confidence: {reply.confidence}]")
    print("Agla sawal: ...")


def main() -> None:
    setup_logging()
    bot = StudyBuddy(STUDY_BUDDY_SYSTEM)
    print("Study Buddy tayyar! Commands: /quit, /reset, /tokens")

    while True: 
        user_input = input("Aap: ")
        if user_input.strip() == "/quit":
            print("Alvida!")
            break
        elif user_input.strip() == "/reset":
            bot.reset()
            print("History reset ho gayi.")
            continue
        elif user_input.strip() == "/tokens":
            count = bot.token_count()
            print(f"Token count: {count}")
            continue

        reply = bot.say(user_input)
        if reply is None:
            print("Jawab nahi mila. Dobara koshish karo.")
        else:
            print_reply(reply)




if __name__ == "__main__":
    main()