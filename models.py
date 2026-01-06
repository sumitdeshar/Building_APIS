from pydantic import BaseModel
from pydantic import Field
from typing import Optional

class CourseCreate(BaseModel):
    title: str = Field(..., min_length=3)
    description: Optional[str] = None



class Course(BaseModel):
    id: int
    title: str
    
class CourseCreateR(BaseModel):
    title: str

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

