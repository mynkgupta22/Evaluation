from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

engine = create_engine("sqlite+aiosqlite:///./test.db")
Session = sessionmaker(bind=engine)
session = Session()
async_session = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
async_session_instance = async_session()
async def get_db():
    db = async_session_instance
    try:
        yield db
    finally:
        await db.close()

