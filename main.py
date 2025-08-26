import requests
import os
from dotenv import load_dotenv


def get_holidays(api_key):
    params = {
        "api_key": api_key,
        "country": "Ru",
        "year": "2025"
    }
    url = 'https://calendarific.com/api/v2/holidays'
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()["response"]["holidays"]


def main(): 
    load_dotenv()
    api_key = os.getenv('API_KEY')
    holidays = get_holidays(api_key)
    months = [
        "Января", 
        "Февраля", 
        "Марта", 
        "Апреля", 
        "Мая", 
        "Июня", 
        "Июля", 
        "Августа",
        "Сентября", 
        "Октября", 
        "Ноября", 
        "Декабря"
    ]
    for element in holidays:
        name_day = element["name"]
        description_day = element["description"]
        data_day = element["date"]["datetime"]["day"]
        data_month = element["date"]["datetime"]["month"]
        print(f'''Дата: {data_day} {months[data_month - 1]},
Название праздника: {name_day}
Описание: {description_day}'''
        )


if __name__ == '__main__':
    main()