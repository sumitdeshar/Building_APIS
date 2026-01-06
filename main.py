from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def root():
    return {"status": "Learning Hub API is running"}

courses = [
    {"id": 1, "title": "Python Basics"},
    {"id": 2, "title": "FastAPI Fundamentals"},
]

@app.get('/courses')
def get_courses1():
    return courses


@app.get('/courses/{course_id}')
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    return {"error": "Course not found"}

@app.get("/search")
def search_courses(keyword: str):
    return [
        course for course in courses
        if keyword.lower() in course["title"].lower()
    ]

@app.get('/ping')
def ping():
    return {'message': 'pong'}


#phase 2
from models import Course, CourseCreateR, CourseUpdate


@app.get("/courses", response_model=list[Course])
def get_courses():
    return courses

@app.post("/courses", response_model=Course)
def create_course(course: CourseCreateR):
    new_id = courses[-1]['id'] + 1 if courses else 1
    new_course = {
        "id": new_id,
        "title": course.title
    }
    courses.append(new_course)
    return new_course

@app.put("/courses/{course_id}", response_model=Course)
def update_course(course_id: int, course: CourseUpdate):
    for c in courses:
        if c["id"] == course_id:
            if course.title is not None:
                c["title"] = course.title
            if course.description is not None:
                c["description"] = course.description
            return c
    return {"error": "Course not found"}



