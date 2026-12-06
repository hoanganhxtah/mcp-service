"""Open-Meteo forecast and geocoding adapter. All timestamps use the location's timezone."""

from datetime import datetime, timezone

from fastapi import HTTPException
import httpx

from core import config

ATTRIBUTION = {
    "name": "Open-Meteo", "url": "https://open-meteo.com/",
    "licence": "CC BY 4.0", "licence_url": "https://creativecommons.org/licenses/by/4.0/",
}


async def _get_json(client: httpx.AsyncClient, url: str, params: dict) -> dict:
    response = await client.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, dict) or data.get("error"):
        raise ValueError("Invalid weather provider response")
    return data


async def get_weather_service(
    location: str | None, latitude: float | None, longitude: float | None,
    country_code: str, forecast_days: int,
) -> dict:
    try:
        async with httpx.AsyncClient(timeout=config.WEATHER_TIMEOUT_SECONDS) as client:
            place = {"name": location, "latitude": latitude, "longitude": longitude}
            api_key = {"apikey": config.WEATHER_API_KEY} if config.WEATHER_API_KEY else {}
            if latitude is None:
                data = await _get_json(client, config.WEATHER_GEOCODING_URL, {
                    "name": location.strip(), "count": 5, "language": "vi",
                    "countryCode": country_code.upper(), **api_key,
                })
                results = data.get("results", [])
                if not results:
                    raise HTTPException(404, "Không tìm thấy địa điểm. Hãy bổ sung tỉnh/thành hoặc tọa độ.")
                candidates = [
                    {key: item.get(key) for key in ("name", "latitude", "longitude", "admin1", "country", "timezone")}
                    for item in results
                ]
                if len(candidates) > 1:
                    return {"status": "needs_location", "candidates": candidates, "source": ATTRIBUTION}
                place = candidates[0]
                latitude, longitude = place["latitude"], place["longitude"]

            weather = await _get_json(client, config.WEATHER_API_URL, {
                "latitude": latitude, "longitude": longitude, "timezone": "auto",
                "forecast_days": forecast_days,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
                "hourly": "temperature_2m,precipitation_probability,precipitation,weather_code",
                "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max,precipitation_sum",
                **api_key,
            })
            if not all(weather.get(key) for key in ("current", "hourly", "daily", "timezone")):
                raise ValueError("Incomplete weather provider response")
            return {
                "status": "ok", "location": place,
                "retrieved_at": datetime.now(timezone.utc).isoformat(),
                "timezone": weather["timezone"],
                "current": weather["current"], "current_units": weather.get("current_units", {}),
                "hourly": weather["hourly"], "hourly_units": weather.get("hourly_units", {}),
                "daily": weather["daily"], "daily_units": weather.get("daily_units", {}),
                "source": ATTRIBUTION,
            }
    except httpx.TimeoutException as exc:
        raise HTTPException(504, "API thời tiết phản hồi chậm. Hãy thử lại sau.") from exc
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise HTTPException(502, "API thời tiết tạm thời không cung cấp dữ liệu hợp lệ.") from exc
