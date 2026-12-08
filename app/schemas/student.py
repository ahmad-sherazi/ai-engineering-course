from pydantic import BaseModel, Field

class StudentIn(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)

class Student(BaseModel):
    id: int
    name: str
    age: int