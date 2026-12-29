from pydantic import BaseModel, ConfigDict


class StudentCreate(BaseModel):
    name: str
    age: int
    department: str
    email: str


class StudentUpdate(BaseModel):
    name: str
    age: int
    department: str
    email: str


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str
    email: str

    model_config = ConfigDict(from_attributes=True)

class AIQuestion(BaseModel):
    question: str


class AIResponse(BaseModel):
    question: str
    answer: str

