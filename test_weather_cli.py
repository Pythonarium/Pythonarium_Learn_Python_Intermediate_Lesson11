"""Point 3: Fast offline unit tests with pytest & monkeypatch mocking."""

import pytest

import weather_client


def test_fetch_weather_mocked(monkeypatch) -> None:
    fake_payload = {"city": "Sydney", "temp_c": 25.0, "condition": "Sunny"}

    def fake_fetch_json(url: str, timeout: float = 5.0) -> dict:
        return fake_payload

    monkeypatch.setattr(weather_client, "fetch_json", fake_fetch_json)
    report = weather_client.fetch_weather("Sydney")
    assert report.city == "Sydney"
    assert report.temp_c == 25.0
    assert report.condition == "Sunny"


def test_celsius_to_fahrenheit() -> None:
    assert weather_client.celsius_to_fahrenheit(25.0) == 77.0


def test_api_error_on_missing_key() -> None:
    with pytest.raises(weather_client.ApiError):
        weather_client.parse_weather({"city": "Sydney"})
