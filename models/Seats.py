from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base

class SeatTypes(Enum):
    REGULAR = 'REGULAR'
    PREMIUM = 'PREMIUM'
    VIP = 'VIP'
class Seats(Base):
    __tablename__ = 'seats'

    id = Column(Integer, primary_key=True)
    screen_id = Column(Integer, nullable=False)
    seat_number = Column(String, nullable=False)
    seat_type = Column(Enum(SeatTypes), default=SeatTypes.REGULAR, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    screen = relationship('Screens', back_populates='seats')
    booked_seats = relationship('BookedSeats', back_populates='seat')