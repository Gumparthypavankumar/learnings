import configparser
from pathlib import Path

_BASE = Path(__file__).parent

def _load(path: str = "settings.ini") -> configparser.ConfigParser:
    cp = configparser.ConfigParser()
    cp.read([
        _BASE / "settings.default.ini",
        _BASE / path
    ])
    return cp


cp = _load("settings.ini")


class Settings:

    # AI Provider
    provider_url: str = cp["ai_provider"]["host"]
    provider_model: str = cp["ai_provider"]["model"]
    provider_api_key: str = cp["ai_provider"]["api_key"]

    # Weather API
    weather_api_host = cp["weather_tool"]["host"]

    def __str__(self) -> str:
        return f"url: {self.provider_url}, model: {self.provider_model}"


settings = Settings()
