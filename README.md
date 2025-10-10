# ETL-пайплайн для сбора вакансий с HH.ru

## Простое API для сбора и анализа вакансий с HeadHunter.

## Быстрый старт

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Запуск приложения
```bash
python main.py
```
### Или напрямую через uvicorn:

```bash
uvicorn main:app --reload --port 8000
```
## API Endpoints

### Основные endpoint'ы
```
GET / - Статус API
GET /stats - Статистика по вакансиям
POST /run-etl - Запуск ETL процесса
```
### Документация

После запуска доступна автоматическая документация:
```
Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc
```
### Использование
```
1. Проверить статус API
curl http://localhost:8000/

2. Получить статистику
curl http://localhost:8000/stats

3. Запустить сбор вакансий
curl -X POST http://localhost:8000/run-etl

```
### Что делает ETL процесс
```
Extract - Парсит вакансии "Python" с HeadHunter
Transform - Обрабатывает и очищает данные
Load - Сохраняет в базу данных SQLite или PostgreSQL
```
### Структура базы данных
```
vacancies_raw - Сырые данные вакансий
vacancies - Обработанные данные
```
### Зависимости
```
FastAPI - Веб-фреймворк
SQLAlchemy - ORM для работы с БД
Uvicorn - ASGI сервер
```

### Структура проекта
```
get_vacancies/
├── .env
├── requirements.txt
src/
├──
  ├── main.py              # Пайплайн для вывода в терминал
  ├── database.py          # Настройки базы данных PostgreSQL
  ├── new_database.py      # Настройки базы данных sqlite
  ├── config.py 
  ├── fastapi_main.py      # FastAPI приложение
  ├── services/
  │   └── vacancy_service.py
  └── etl/
      ├── extract/
      │   └── hhparser.py
      ├── transform/
      │   └── data_processor.py
      └── load/
          └── database_louder.py
  └── models/
      ├── models.py

```
