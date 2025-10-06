import requests

class HHParser:
    def __init__(self, url: str = 'https://api.hh.ru/'):
        self.url = url

    def get_vacancy(self, vacancy: str):
        params = {
            'text': vacancy,
            'area': 1
        }
        try:
            response = requests.get(self.url, data=params)
            response.raise_for_status()
            data = response.json()
            return data
        except requests.RequestException as e:
            return f'Ошибка при запросе к API: {e}'
        except ValueError as e:
            return f'Ошибка при парсинге JSON: {e}'