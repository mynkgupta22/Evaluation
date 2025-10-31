from pydantic import BaseModel
from datetime import datetime

class BookingCreate(BaseModel):
    show_id: int
    seat_ids: List[int]  # List of seat IDs to be booked

class BookingResponse(BaseModel):
    id: int
    user_id: int
    show_id: int
    booking_time: datetime
    total_price: int
    status: BookingStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True

class BookedSeatResponse(BaseModel):
    id: int
    booking_id: int
    seat_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True           