from sqlalchemy import Column, String, Integer, DateTime, JSON, Text
from src.new_database import Base
from datetime import datetime

Base.metadata.clear()

class VacancyRaw(Base):
    __tablename__ = 'vacancies_raw'

    id = Column(Integer, primary_key=True, autoincrement=True)
    json_data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Vacancy(Base):
    __tablename__ = 'vacancies'

    id = Column(String, primary_key=True)
    name = Column(String)
    company_name = Column(String)
    skills_text = Column(Text)
    salary_from = Column(Integer)
    salary_to = Column(Integer)
    url = Column(String)
    created_at = Column(DateTime)



