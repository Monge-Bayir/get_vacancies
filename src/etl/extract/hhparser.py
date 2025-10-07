import requests
import time
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


class HHParser:
    """Парсер вакансий с HeadHunter API"""

    def __init__(self, base_url: str = "https://api.hh.ru"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'DE-Parser/1.0',
            'Accept': 'application/json'
        })

    def fetch_vacancies(self,
                        search_text: str = "Data Engineer",
                        area: int = 1,
                        per_page: int = 50,
                        pages: int = 2) -> List[Dict]:
        """Получает вакансии с HH.ru API"""
        all_vacancies = []

        for page in range(pages):
            try:
                params = {
                    "text": search_text,
                    "area": area,
                    "per_page": per_page,
                    "page": page
                }

                logger.info(f"Fetching page {page + 1}/{pages}")
                response = self.session.get(
                    f"{self.base_url}/vacancies",
                    params=params,
                    timeout=10
                )
                response.raise_for_status()

                data = response.json()
                vacancies = data.get('items', [])

                if not vacancies:
                    logger.info("No more vacancies found")
                    break

                all_vacancies.extend(vacancies)
                logger.info(f"Fetched {len(vacancies)} vacancies from page {page + 1}")

                time.sleep(0.2)

            except Exception as e:
                logger.error(f"Error fetching page {page}: {e}")
                break

        return all_vacancies