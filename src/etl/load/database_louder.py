from sqlalchemy.orm import Session
import pandas as pd
import logging
from src.models.models import VacancyRaw, Vacancy
from datetime import datetime

logger = logging.getLogger(__name__)


class DatabaseLoader:
    """Загрузчик данных в БД"""

    @staticmethod
    def save_raw_vacancies(db: Session, vacancies_data: list):
        """Сохраняет сырые данные в БД"""
        try:
            for vacancy in vacancies_data:
                vacancy_raw = VacancyRaw(
                    json_data=vacancy,
                    created_at=datetime.utcnow()
                )
                db.add(vacancy_raw)

            db.commit()
            logger.info(f"✅ Saved {len(vacancies_data)} raw vacancies")

        except Exception as e:
            db.rollback()
            logger.error(f"❌ Error saving raw vacancies: {e}")
            raise

    @staticmethod
    def save_clean_vacancies(db: Session, clean_df: pd.DataFrame):
        """Сохраняет очищенные данные в БД"""
        try:
            for _, row in clean_df.iterrows():
                if pd.notna(row['id']):
                    vacancy = Vacancy(
                        id=str(row['id']),
                        name=row['name'],
                        company_name=row['company_name'],
                        skills_text=row['skills_text'],
                        salary_from=row['salary_from'],
                        salary_to=row['salary_to'],
                        url=row['url'],
                        created_at=row['created_at']
                    )
                    db.merge(vacancy)

            db.commit()
            logger.info(f"✅ Saved {len(clean_df)} clean vacancies")

        except Exception as e:
            db.rollback()
            logger.error(f"❌ Error saving clean vacancies: {e}")
            raise