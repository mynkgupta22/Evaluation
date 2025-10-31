from pydantic import BaseModel
from datetime import datetime

class MovieCreate(BaseModel):
    title: str
    description: Optional[str] = None
    duration: int  # duration in minutes
    genre: str
    release_date: datetime

class MovieResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    duration: int
    genre: str
    release_date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True    