from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
import os
import logging

logger = logging.getLogger(__name__)

# Настройка БД
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "vacancies.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """Создает все таблицы в базе данных"""
    try:
        # Импортируем модели для их регистрации
        from models.models import VacancyRaw, Vacancy

        # Создаем таблицы
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Таблицы созданы в БД")

        # Проверяем созданные таблицы
        with engine.connect() as conn:
            result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
            tables = [row[0] for row in result]
            logger.info(f"📊 Созданные таблицы: {tables}")

    except Exception as e:
        logger.error(f"❌ Ошибка создания таблиц: {e}")
        raise