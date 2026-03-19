

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from weather_cli.api import _weather_icon


class TestWeatherIcon:
    def test_thunder(self):
        assert _weather_icon("Thunderstorm") == "⛈ "

    def test_snow(self):
        assert _weather_icon("Light Snow") == "❄️ "

    def test_rain(self):
        assert _weather_icon("Moderate Rain") == "🌦 "

    def test_sunny(self):
        assert _weather_icon("Sunny") == "☀️ "

    def test_clear(self):
        assert _weather_icon("Clear") == "🌙 "

    def test_overcast(self):
        assert _weather_icon("Overcast") == "☁️ "

    def test_unknown(self):
        assert _weather_icon("something weird") == "🌤 "
