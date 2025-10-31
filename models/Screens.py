from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base

class Screens(Base):
    __tablename__ = 'screens'

    id = Column(Integer, primary_key=True)
    theatre_id = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    theatre = relationship('Theatres', back_populates='screens')
    seats = relationship('Seats', back_populates='screen')