


def celsius_to_fahrenheit(celsius: int) -> int:
    """Convert *celsius* to Fahrenheit, rounded to nearest integer."""
    return round(celsius * 9 / 5 + 32)


def kmph_to_mph(kmph: int) -> int:
    """Convert km/h to mph."""
    return round(kmph * 0.621371)


def uv_label(uv: int) -> str:
    """Return a human-readable UV index label."""
    if uv <= 2:  return "Low"
    if uv <= 5:  return "Moderate"
    if uv <= 7:  return "High"
    if uv <= 10: return "Very High"
    return "Extreme"
