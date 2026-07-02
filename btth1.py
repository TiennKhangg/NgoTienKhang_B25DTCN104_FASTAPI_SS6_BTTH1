from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field
app = FastAPI()
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]
class Course(BaseModel):
    id: int = Field(...)
    code : str = Field(...)
    name : str = Field(...)
    duration : int = Field(...)
    fee : int = Field(...)

@app.get("/courses")
def show_all():
    return courses
@app.get("/courses/{course_id}")
def find_by_id(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            return i
    raise HTTPException(
        status_code=404,
        detail="Course not tìm thấy"
    )
@app.post("/courses")
def new_courses(new_courses = Course ):
    courses.append(new_courses.model_dump())
    return{"Message" : "Thêm thành công môn học mới",
           "Courses" : new_courses.model_dump()}
@app.delete("/courses/{course_id}")
def delete_courses(course_id : int):
    for i in courses:
        if i["id"] == course_id:
            courses.remove(i)
            return{"message" : "Xóa thành công"}
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy"
    )
@app.put("/courses/{course_id}")
def update_course(course_id:int, updated_course:Course ):
    for i in courses:
        if i["id"] == course_id:
            courses[i] = updated_course.model_dump()
            return{"message" : "Cập nhật thành công",
                   "course" : courses[i]}
    raise HTTPException(
        status_code=404,
        detail="Tìm k thấy"
    )