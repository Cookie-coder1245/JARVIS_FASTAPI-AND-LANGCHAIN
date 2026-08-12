
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession
)

from sqlalchemy.orm import DeclarativeBase


DATABASE_URL = "sqlite+aiosqlite:///./jarvis.db"


# Base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass


# Async database engine
engine = create_async_engine(
    DATABASE_URL,
    echo=True
)


# Async session factory
SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)


# FastAPI database dependency
async def get_db():

    async with SessionLocal() as db:
        yield db

