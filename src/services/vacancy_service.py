from sqlalchemy.orm import Session
from src.models.models import Vacancy, VacancyRaw
import logging

logger = logging.getLogger(__name__)


class VacancyService:
    """Сервис для работы с вакансиями"""

    @staticmethod
    def get_vacancies(db: Session, skip: int = 0, limit: int = 100):
        """Получает список вакансий"""
        return db.query(Vacancy).offset(skip).limit(limit).all()

    @staticmethod
    def get_vacancy_stats(db: Session):
        """Получает статистику по вакансиям"""
        from sqlalchemy import func

        total_vacancies = db.query(Vacancy).count()
        total_raw = db.query(VacancyRaw).count()

        avg_salary_from = db.query(func.avg(Vacancy.salary_from)).scalar()
        avg_salary_to = db.query(func.avg(Vacancy.salary_to)).scalar()

        return {
            "total_vacancies": total_vacancies,
            "total_raw": total_raw,
            "avg_salary_from": round(avg_salary_from or 0),
            "avg_salary_to": round(avg_salary_to or 0)
        }