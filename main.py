from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from fastapi import Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from database import(
    add_student_db,
    view_student_db,
    search_student_db,
    remove_student_db,
    update_student_db
)

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    course: str
    marks: int


@app.get("/students")
def get_students():
    return view_student_db()

@app.post("/students")
def add_student(student: Student):
    add_student_db(
        student.name,
        student.age,
        student.course,
        student.marks
    )
    return {"message": "Student Added Successfully"}

@app.get("/students/{student_id}")
def get_student(student_id: int):
    student = search_student_db(student_id)
    if student:
        return student
    if student:
        raise HTTPException(
            status_code=404,
            detail= "student not found"
        )
        
    

@app.delete("/students/{student_id}")
def get_student(student_id: int):
    remove = remove_student_db(student_id)
    if remove:
        return{"message":"student removed suucesfuly"}
    if remove:
        raise HTTPException(
            status_code=404,
            detail= "student not found"
        )

@app.put("/students/{student_id}")
def update_student(student_id:int, student:Student):
    updated = update_student_db(
        student.name,
        student.age,
        student.course,
        student.marks,
        student_id
    )

    if updated:
        return{"message":"student updated succesfully"}
    if not updated:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )


app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )