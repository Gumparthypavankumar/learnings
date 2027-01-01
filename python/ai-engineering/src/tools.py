from datetime import datetime

import requests
from requests.exceptions import RequestException

from config.settings import settings
from src.log import logging


def get_current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z%z")


def get_weather_of_city(city: str) -> str | None:
    try:
        response = requests.get(f"{settings.weather_api_host}/{city}?format=3", timeout=10)
        return response.text
    except RequestException as e:
        logging.error(f"Request failed for city {city} {str(e)}", stack_info=False)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Return current date and time as formatted string",
            "parameters": {"type": "object", "properties": {}},
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather_of_city",
            "description": "Return weather of a city provided as parameter",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City to search for"
                    },
                },
                "required": ["city"]
            }
        }
    }
]

NAME_TO_CALL = {
    "get_current_time": get_current_time,
    "get_weather_of_city": get_weather_of_city
}
