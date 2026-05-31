import json
from json import JSONDecodeError
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

COURSES_FILE = Path(__file__).with_name("courses.json")


class Course(BaseModel):
    model_config = ConfigDict(extra="forbid")

    course_name: str = Field(min_length=1)
    year: str = Field(min_length=1)
    semester: str = Field(min_length=1)
    grade: str = Field(min_length=1)


def read_courses() -> list[dict]:
    try:
        with COURSES_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except JSONDecodeError:
        raise HTTPException(status_code=500, detail="courses.json is not valid JSON")

    if not isinstance(data, list):
        raise HTTPException(status_code=500, detail="courses.json must contain a list")

    return data


def write_courses(courses: list[dict]) -> None:
    with COURSES_FILE.open("w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


@app.get("/courses")
def get_courses() -> list[dict]:
    return read_courses()


@app.post("/courses")
def create_course(course: Course) -> dict:
    courses = read_courses()
    new_course = course.model_dump()
    courses.append(new_course)
    write_courses(courses)
    return new_course
