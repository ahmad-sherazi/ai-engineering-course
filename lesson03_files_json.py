import json
from pydantic import BaseModel, ValidationError

def save_json(data: dict | list, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_json(path: str) -> dict | list | None:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File nahi mili: {path}")
        return None
    except json.JSONDecodeError:
        print(f"File ka JSON kharab hai: {path}")
        return None

class Student(BaseModel):
    name: str
    age: int
    skills: list[str] = []

class Chat(BaseModel):
    role: str
    content: str

def parse_student(data: dict) -> Student | None:
    try:
        return Student(**data)
    except ValidationError as e:
        print("Data galat hai:")
        print(e)
        return None

def parse_chat(data: dict) -> Chat | None:
    try:
        return Chat(**data)
    except ValidationError as e:
        print("Data galat hai:")
        print(e)
        return None

def main():
    chats = [
        {"role": "user", "content": "AI Engineer ka safar shuru!"},
        {"role": "assistant", "content": "Salam Ahmad! AI Engineer ka safar shuru."}
    ]
    save_json(chats, "chats.json")

    loaded_chats = load_json("chats.json")

    for chat_data in loaded_chats:
        chat = parse_chat(chat_data)
        if chat:
            print(chat)
            print(chat.role, chat.content)
            print(chat.model_dump())
            print(chat.model_dump_json())
        

    good = {"name": "Ahmad", "age": 20, "skills": ["python", "rag"]}
    save_json(good, "student.json")

    loaded = load_json("student.json")
    print(loaded)



    student = parse_student(loaded)
    if student:
        print(student)
        print(student.name, student.age)
        print(student.model_dump())
        print(student.model_dump_json())

    bad = {"name": "Ali", "age": "25"}
    parse_student(bad)

    load_json("nahi_hai.json")

if __name__ == "__main__":
    main()




