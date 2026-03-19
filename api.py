
import urllib.request
import urllib.parse
import urllib.error
import json
from typing import Tuple, Optional


BASE_URL = "https://wttr.in/{city}?format=j1"


def fetch_weather(city: str) -> Tuple[Optional[dict], Optional[str]]:
    """
    Fetch current weather for *city*.

    Returns
    -------
    (data, None)  on success  — data is a normalised dict
    (None, error) on failure  — error is a human-readable string
    """
    encoded_city = urllib.parse.quote(city)
    url = BASE_URL.format(city=encoded_city)

    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "weather-cli/1.0 (github python project)"},
        )
        with urllib.request.urlopen(req, timeout=8) as response:
            raw = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return None, f"HTTP error {e.code}: city not found or service unavailable."
    except urllib.error.URLError:
        return None, "Network error — check your internet connection."
    except json.JSONDecodeError:
        return None, "Unexpected response from weather service."
    except Exception as e:
        return None, f"Unexpected error: {e}"

    return _parse(raw, city), None


def _parse(raw: dict, city: str) -> dict:
    """Normalise the wttr.in JSON into a flat, friendly dict."""
    current   = raw["current_condition"][0]
    area      = raw["nearest_area"][0]
    today     = raw["weather"][0]
    tomorrow  = raw["weather"][1] if len(raw["weather"]) > 1 else None

    # Resolve a readable location name
    area_name    = area["areaName"][0]["value"]
    country_name = area["country"][0]["value"]
    location     = f"{area_name}, {country_name}" if area_name.lower() != city.lower() else city

    description = current["weatherDesc"][0]["value"]

    return {
        "location":    location,
        "description": description,
        "icon":        _weather_icon(description),
        "temp_c":      int(current["temp_C"]),
        "feels_like":  int(current["FeelsLikeC"]),
        "humidity":    int(current["humidity"]),
        "wind_kmph":   int(current["windspeedKmph"]),
        "wind_dir":    current["winddir16Point"],
        "visibility":  int(current["visibility"]),
        "uv_index":    int(current["uvIndex"]),
        "pressure":    int(current["pressure"]),
        "temp_max":    int(today["maxtempC"]),
        "temp_min":    int(today["mintempC"]),
        "sunrise":     today["astronomy"][0]["sunrise"],
        "sunset":      today["astronomy"][0]["sunset"],
        "tomorrow_max": int(tomorrow["maxtempC"]) if tomorrow else None,
        "tomorrow_min": int(tomorrow["mintempC"]) if tomorrow else None,
        "tomorrow_desc": tomorrow["hourly"][4]["weatherDesc"][0]["value"] if tomorrow else None,
    }


def _weather_icon(description: str) -> str:
    """Map a weather description to a simple emoji icon."""
    desc = description.lower()
    if "thunder" in desc:           return "⛈ "
    if "snow" in desc:              return "❄️ "
    if "sleet" in desc:             return "🌨 "
    if "heavy rain" in desc:        return "🌧 "
    if "rain" in desc:              return "🌦 "
    if "drizzle" in desc:           return "🌦 "
    if "fog" in desc or "mist" in desc: return "🌫 "
    if "overcast" in desc:          return "☁️ "
    if "cloudy" in desc:            return "⛅ "
    if "partly" in desc:            return "⛅ "
    if "sunny" in desc:             return "☀️ "
    if "clear" in desc:             return "🌙 "
    return "🌤 "
