from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base 

class BookedSeats(Base):
    __tablename__ = 'booked_seats'

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer, nullable=False)
    seat_id = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    booking = relationship('Bookings', back_populates='booked_seats')
    seat = relationship('Seats', back_populates='booked_seats')
