from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from src.config import settings

engine = create_engine(
    url=settings.database_url_psycopg,
    echo=True
)
session = sessionmaker(engine)

class Base(DeclarativeBase):
    pass