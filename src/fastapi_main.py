from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import logging

from new_database import get_db
from services.vacancy_service import VacancyService
from etl.extract.hhparser import HHParser
from etl.transform.data_processor import DataProcessor
from etl.load.database_louder import DatabaseLoader

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Vacancy API", version="1.0")


@app.get("/")
def root():
    return {"message": "Vacancy API is running"}


@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    """Получить статистику вакансий"""
    stats = VacancyService.get_vacancy_stats(db)
    return stats


@app.post("/run-etl")
def run_etl(db: Session = Depends(get_db)):
    """Запустить ETL процесс"""
    try:
        # EXTRACT
        parser = HHParser()
        raw_vacancies = parser.fetch_vacancies(search_text="Developer", pages=1)

        if not raw_vacancies:
            return {"error": "No vacancies fetched"}

        # TRANSFORM
        processor = DataProcessor()
        clean_df = processor.transform_raw_to_clean(raw_vacancies)

        # LOAD
        DatabaseLoader.save_raw_vacancies(db, raw_vacancies)
        DatabaseLoader.save_clean_vacancies(db, clean_df)

        return {
            "status": "success",
            "vacancies_processed": len(clean_df)
        }

    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)