import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="AI Engineer Course API")

BASE_URL = "https://jsonplaceholder.typicode.com"

@app.get("/")
async def root() -> dict:
    return {"message": "Salam! Server chal raha hai."}

@app.get("/hello/{name}")
async def hello(name: str) -> dict:
    return {"message": f"Salam {name}!"}

@app.get("/search")
async def search(q: str, limit: int = 5) -> dict:
    return {"query": q, "limit": limit}

class StudentIn(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)

class Student(BaseModel):
    id: int
    name: str
    age: int

class Message(BaseModel):
    message: str
    role: str = "system"


students: dict[int, Student] = {}
messages: list[Message] = []

@app.post("/messages", response_model=Message, status_code=201)
async def create_message(message: Message) -> Message:
    messages.append(message)
    return message

@app.get("/messages", response_model=list[Message])
async def list_messages() -> list[Message]:
    return messages

@app.delete("/students/{student_id}", status_code=204)
async def delete_student(student_id: int) -> None:
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student nahi mila")
    del students[student_id]

@app.post("/students", response_model=Student, status_code=201)
async def create_student(student: StudentIn) -> Student:
    new_id = len(students) + 1
    new_student = Student(id=new_id, **student.model_dump())
    students[new_id] = new_student
    return new_student

@app.get("/students", response_model=list[Student])
async def list_students() -> list[Student]:
    return list(students.values())

@app.get("/students/{student_id}", response_model=Student)
async def get_student(student_id: int) -> Student:
    student = students.get(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student nahi mila")
    return student

class ExternalUser(BaseModel):
    id: int
    name: str
    email: str


@app.get("/external-user/{user_id}", response_model=ExternalUser)
async def external_user(user_id: int) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        try:
            response = await client.get(f"{BASE_URL}/users/{user_id}")
            response.raise_for_status()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise HTTPException(status_code=404, detail="User nahi mila")
            raise HTTPException(status_code=502, detail="External server ne error diya")
        except httpx.RequestError:
            raise HTTPException(status_code=502, detail="External server se rabta nahi hua")
    return response.json()