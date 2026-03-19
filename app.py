

import argparse
import sys

from weather_cli.api import fetch_weather
from weather_cli.display import display_weather, display_error
from weather_cli.utils import celsius_to_fahrenheit


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="weather-cli",
        description="🌤  Beautiful terminal weather — powered by wttr.in",
        epilog="Example:  python main.py London --unit f",
    )
    parser.add_argument(
        "city",
        nargs="+",
        help="City name (e.g. 'New York', 'Tokyo', 'Mumbai')",
    )
    parser.add_argument(
        "--unit", "-u",
        choices=["c", "f"],
        default="c",
        help="Temperature unit: c = Celsius (default), f = Fahrenheit",
    )
    parser.add_argument(
        "--version", "-v",
        action="version",
        version="weather-cli 1.0.0",
    )
    return parser


def run() -> None:
    parser = build_parser()
    args   = parser.parse_args()

    city = " ".join(args.city)

    print(f"\n  🔍  Fetching weather for \033[1m{city}\033[0m ...\n")

    data, error = fetch_weather(city)

    if error:
        display_error(error)
        sys.exit(1)

    if args.unit == "f":
        data["temp_c"]      = celsius_to_fahrenheit(data["temp_c"])
        data["feels_like"]  = celsius_to_fahrenheit(data["feels_like"])
        data["temp_max"]    = celsius_to_fahrenheit(data["temp_max"])
        data["temp_min"]    = celsius_to_fahrenheit(data["temp_min"])
        data["unit"]        = "°F"
    else:
        data["unit"] = "°C"

    display_weather(data)
