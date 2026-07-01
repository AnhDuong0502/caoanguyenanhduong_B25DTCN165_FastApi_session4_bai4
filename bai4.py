from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()
students = []


class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr = Field(...)
    age: int
    course: str
    phone: str


@app.post("/students")
def create_student(student: Student):
    for s in students:
        if s["email"] == student.email:
            raise HTTPException(status_code=400, detail="Email đã tồn tại")
        students.append(student.dict())

    return {"message": "Thêm học viên thành công", "student": student}
