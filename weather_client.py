"""Point 1: Weather REST API client module (stdlib only)."""

import json
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass


class ApiError(Exception):
    """Raised when the weather API request or payload fails."""


@dataclass(frozen=True)
class WeatherReport:
    city: str
    temp_c: float
    condition: str


def celsius_to_fahrenheit(temp_c: float) -> float:
    return temp_c * 9 / 5 + 32


def parse_weather(payload: dict) -> WeatherReport:
    try:
        return WeatherReport(
            city=payload["city"],
            temp_c=float(payload["temp_c"]),
            condition=payload["condition"],
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise ApiError(f"Invalid API payload: {exc}") from exc


def fetch_json(url: str, timeout: float = 5.0) -> dict:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
        raise ApiError(f"Network or JSON error: {exc}") from exc


def fetch_weather(city: str) -> WeatherReport:
    safe_city = urllib.parse.quote(city)
    url = f"https://api.example.com/weather?city={safe_city}"
    return parse_weather(fetch_json(url))
