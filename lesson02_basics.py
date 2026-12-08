def first_n(items: list, n: int) -> list:
    return items[:n]

def make_upper(words: list[str]) -> list[str]:
    return [w.upper() for w in words]

def find_longest_word(words: list[str]) -> str:
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


def make_student(name: str, skill: str) -> dict:
    return {"name": name, "skill": skill}

def count_words(text: str) -> dict[str, int]:
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

class ChatHistory:
    def __init__(self):
        self.messages = []

    def add_message(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})

    def last_message(self) -> dict | None:
        if self.messages:
            return self.messages[-1]
        return None

    def show(self) -> None:
        for msg in self.messages:
            print(f"{msg['role']}: {msg['content']}")

def main():
    skills = ["python", "rag", "agents", "mcp"]
    print(first_n(skills, 2))
    print(make_upper(skills))
    print(make_student("Ahmad", "Python"))
    print(count_words("AI is fun and AI is the future"))
    print(find_longest_word(skills))

    chat = ChatHistory()
    chat.add_message("user", "RAG kya hai?")
    chat.add_message("assistant", "RAG matlab retrieval se jawab banana.")
    chat.add_message("assistant", "Ahmad is learning AI.")
    chat.add_message("user", "AI Engineer ka safar shuru!")
    print(chat.last_message())
    
    chat.show()

if __name__ == "__main__":
    main()            