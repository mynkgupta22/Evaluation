from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base

class Shows(Base):
    __tablename__ = 'shows'

    id = Column(Integer, primary_key=True)
    movie_id = Column(Integer, nullable=False)
    screen_id = Column(Integer, nullable=False)
    show_time = Column(DateTime, nullable=False)
    price = Column(Integer, nullable=False)  # Assuming price in cents for simplicity
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    movie = relationship('Movies', back_populates='shows')
    screen = relationship('Screens', back_populates='shows')
    bookings = relationship('Bookings', back_populates='show')
