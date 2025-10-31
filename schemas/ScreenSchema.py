from pydantic import BaseModel
from datetime import datetime

class ScreenCreate(BaseModel):
    theatre_id: int
    name: str
    
class ScreenResponse(BaseModel):
    id: int
    theatre_id: int
    name: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True