import pandas as pd
import logging
from typing import List, Dict
from datetime import datetime

logger = logging.getLogger(__name__)


class DataProcessor:
    """Обработчик данных вакансий"""

    @staticmethod
    def transform_raw_to_clean(vacancies: List[Dict]) -> pd.DataFrame:
        """Трансформирует сырые данные в очищенные"""
        processed_data = []

        for vacancy in vacancies:
            try:
                # Безопасное извлечение данных
                salary = vacancy.get('salary') or {}
                employer = vacancy.get('employer') or {}
                snippet = vacancy.get('snippet') or {}

                # Пропускаем вакансии без зарплаты
                if not salary.get('from') and not salary.get('to'):
                    continue

                processed_vacancy = {
                    'id': str(vacancy.get('id', '')),
                    'name': vacancy.get('name', ''),
                    'company_name': employer.get('name', ''),
                    'skills_text': f"{snippet.get('requirement', '')} {snippet.get('responsibility', '')}",
                    'salary_from': salary.get('from'),
                    'salary_to': salary.get('to'),
                    'url': vacancy.get('alternate_url', ''),
                    'created_at': datetime.strptime(vacancy['created_at'], '%Y-%m-%dT%H:%M:%S%z') if vacancy.get(
                        'created_at') else None
                }
                processed_data.append(processed_vacancy)

            except Exception as e:
                logger.warning(f"Error processing vacancy {vacancy.get('id')}: {e}")
                continue

        return pd.DataFrame(processed_data)