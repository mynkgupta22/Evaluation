from pydantic import BaseModel
from datetime import datetime

class TheatreCreate(BaseModel):
    name: str
    location: str

class TheatreResponse(BaseModel):
    id: int
    name: str
    location: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True    