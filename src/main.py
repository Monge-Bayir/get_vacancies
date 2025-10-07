import logging
from sqlalchemy.orm import Session
from sqlalchemy import text  # Добавь этот импорт
from new_database import engine, Base, get_db
from etl.extract.hhparser import HHParser
from etl.transform.data_processor import DataProcessor
from etl.load.database_louder import DatabaseLoader
from services.vacancy_service import VacancyService

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_tables_manual():
    """Создает таблицы вручную"""
    from sqlalchemy import text

    with engine.connect() as conn:
        # Таблица для сырых данных
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS vacancies_raw (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                json_data TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))

        # Таблица для обработанных данных
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS vacancies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                company_name TEXT,
                skills_text TEXT,
                salary_from INTEGER,
                salary_to INTEGER,
                url TEXT, 
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        conn.commit()
        logger.info("✅ Таблицы созданы вручную")


def init_db():
    """Создает таблицы в БД"""
    try:
        # Сначала попробуем создать вручную
        create_tables_manual()

        # Проверим что таблицы создались
        with engine.connect() as conn:
            result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
            tables = [row[0] for row in result]
            logger.info(f"📊 Созданные таблицы: {tables}")

            # Если таблиц нет, создадим их явно
            if 'vacancies_raw' not in tables:
                logger.info("Создаем таблицы явно...")
                create_tables_manual()

    except Exception as e:
        logger.error(f"❌ Ошибка создания таблиц: {e}")
        raise


def run_etl_pipeline():
    """Запускает полный ETL пайплайн"""
    logger.info("🚀 Starting ETL pipeline")

    try:
        # 1. Инициализация БД
        init_db()

        # 2. EXTRACT
        parser = HHParser()
        raw_vacancies = parser.fetch_vacancies(search_text="Python", pages=1)
        logger.info(f"📥 EXTRACT: {len(raw_vacancies)} vacancies")

        if not raw_vacancies:
            logger.error("❌ No vacancies fetched")
            return

        # 3. TRANSFORM
        processor = DataProcessor()
        clean_df = processor.transform_raw_to_clean(raw_vacancies)
        logger.info(f"🔄 TRANSFORM: {len(clean_df)} vacancies processed")

        # 4. LOAD
        with Session(engine) as db:
            DatabaseLoader.save_raw_vacancies(db, raw_vacancies)
            DatabaseLoader.save_clean_vacancies(db, clean_df)

            # Показываем статистику
            stats = VacancyService.get_vacancy_stats(db)
            logger.info(f"📊 STATS: {stats}")

        logger.info("🎉 ETL pipeline completed!")

    except Exception as e:
        logger.error(f"❌ Pipeline failed: {e}")
        raise


if __name__ == "__main__":
    run_etl_pipeline()