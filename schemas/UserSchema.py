from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class UserRoles(str, Enum):
    ADMIN = 'ADMIN'
    USER =  'USER'


class UserCreate(BaseModel):
    username: str
    email: str
    password: str
class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: UserRoles
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
        arbitrary_types_allowed = True    