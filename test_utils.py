

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from weather_cli.utils import celsius_to_fahrenheit, kmph_to_mph, uv_label


class TestCelsiusToFahrenheit:
    def test_freezing(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_body_temp(self):
        assert celsius_to_fahrenheit(37) == 99

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40


class TestKmphToMph:
    def test_zero(self):
        assert kmph_to_mph(0) == 0

    def test_hundred(self):
        assert kmph_to_mph(100) == 62


class TestUvLabel:
    def test_low(self):
        assert uv_label(1) == "Low"
        assert uv_label(2) == "Low"

    def test_moderate(self):
        assert uv_label(3) == "Moderate"

    def test_high(self):
        assert uv_label(6) == "High"

    def test_very_high(self):
        assert uv_label(9) == "Very High"

    def test_extreme(self):
        assert uv_label(11) == "Extreme"
