import requests
from pydantic import BaseModel, ValidationError

BASE_URL = "https://jsonplaceholder.typicode.com"

class User(BaseModel):
    id: int
    name: str
    email: str

class Todo(BaseModel):
    id: int
    userId: int
    title: str
    completed: bool

def get_todo(todo_id: int) -> dict | None:
    try:
        response = requests.get(f"{BASE_URL}/todos/{todo_id}", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Server ne bohat der laga di (timeout).")
    except requests.exceptions.HTTPError as e:
        print(f"Server ne error diya: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network ka masla: {e}")
    return None

def parse_todo(data: dict) -> Todo | None:
    try:
        return Todo(**data)
    except ValidationError as e:
        print("Todo ka data galat hai:")
        print(e)
        return None

def get_user(user_id: int) -> dict | None:
    try:
        response = requests.get(f"{BASE_URL}/users/{user_id}", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("Server ne bohat der laga di (timeout).")
    except requests.exceptions.HTTPError as e:
        print(f"Server ne error diya: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network ka masla: {e}")
    return None    

def parse_user(data: dict) -> User | None:
    try:
        return User(**data)
    except ValidationError as e:
        print("User ka data galat hai:")
        print(e)
        return None

def create_post(title: str, body: str, user_id: int) -> dict | None:
    payload = {"title": title, "body": body, "userId": user_id}
    try:
        response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Post nahi ban saka: {e}")
        return None    

def main():
    data = get_user(1)
    print(data)
    if data:
        user = parse_user(data)
        if user:
            print(user.name, user.email)

    print(get_user(9999))

    todo_data = get_todo(1)
    print(todo_data)
    if todo_data:
        todo = parse_todo(todo_data)
        if todo:
            print(todo.title, todo.completed)

    post = create_post("Mera pehla post", "Salam AI!", 1)
    print(post)

if __name__ == "__main__":
    main()
    