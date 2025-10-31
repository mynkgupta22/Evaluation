from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base

class BookingStatus(Enum):
    CONFIRMED = 'CONFIRMED'
    CANCELLED = 'CANCELLED'

class Bookings(Base):   
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    show_id = Column(Integer, nullable=False)
    booking_time = Column(DateTime, default=datetime.utcnow)
    total_price = Column(Integer, nullable=False)  # Assuming price in cents for simplicity
    status = Column(Enum(BookingStatus), default=BookingStatus.CONFIRMED, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship('Users', back_populates='bookings')
    show = relationship('Shows', back_populates='bookings')
    booked_seats = relationship('BookedSeats', back_populates='booking')