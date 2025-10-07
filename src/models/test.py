from src.database_sqlite import engine, Base
from models import VacancyRaw, Vacancy
from sqlalchemy import text


def test_tables():
    """Проверяет что таблицы созданы"""
    # Пересоздаем таблицы на всякий случай
    from src.database_sqlite import Base
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
        tables = [row[0] for row in result]
        print("📊 Таблицы в БД:", tables)

        if 'vacancies_raw' in tables:
            result = conn.execute(text("PRAGMA table_info(vacancies_raw);"))
            columns = [(row[1], row[2]) for row in result]
            print("📋 Структура vacancies_raw:", columns)

        # Коммитим изменения
        conn.commit()


if __name__ == "__main__":
    test_tables()

if __name__ == "__main__":
    test_tables()