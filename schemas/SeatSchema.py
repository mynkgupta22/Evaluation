from pydantic import BaseModel
from datetime import datetime

class SeatCreate(BaseModel):
    screen_id: int
    seat_number: str
    seat_type: SeatTypes


class SeatResponse(BaseModel):
    id: int
    screen_id: int
    seat_number: str
    seat_type: SeatTypes
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True

    