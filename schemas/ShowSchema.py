from pydantic import BaseModel
from datetime import datetime

class ShowCreate(BaseModel):
    movie_id: int
    screen_id: int
    show_time: datetime
    price: int  # Assuming price in cents for simplicity

class ShowResponse(BaseModel):
    id: int
    movie_id: int
    screen_id: int
    show_time: datetime
    price: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True    