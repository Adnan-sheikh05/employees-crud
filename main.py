from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import SQLModel, Session, select
from sqlalchemy.exc import OperationalError
from database import engine, get_session
from models import courses
app = FastAPI()
@app.on_event("startup")
def on_startup():
     try:
          SQLModel.metadata.create_all(engine)
          print("Database Connected Successfully!")
        
     except OperationalError as e:
          print("Database Connection Failed:", e)


# CREATE
@app.post("/course")
def add_course(course: courses, session: Session = Depends(get_session)):
    session.add(course)
    session.commit()
    session.refresh(course)
    return course


# READ ALL
@app.get("/courses")
def get_all_courses(session: Session = Depends(get_session)):
    return session.exec(select(courses)).all()


# READ ONE
@app.get("/course/{course_id}")
def get_course(course_id: int, session: Session = Depends(get_session)):
    course = session.get(courses , course_id)

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course nahi mila"
        )

    return course

# UPDATE
@app.put("/course/{course_id}")
def update_course(
    course_id: int,
    updated: courses,
    session: Session = Depends(get_session)
):
    course = session.get(courses, course_id)

    if not course:
        raise HTTPException(status_code=404, detail="Course nahi mila")

    course.course_name = updated.course_name
    course.duration = updated.duration
    course.fees = updated.fees

    session.add(course)
    session.commit()
    session.refresh(course)

    return course
# DELETE
@app.delete("/courses/{course_id}")
def delete_course(
    course_id: int,
    session: Session = Depends(get_session)
):
    course = session.get(courses, course_id)

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course nahi mila"
        )

    session.delete(course)
    session.commit()

    return {"message": "Course deleted successfully"}