

from weather_cli.colors import (
    RESET, BOLD, DIM,
    CYAN, BLUE, YELLOW, GREEN, RED, MAGENTA, WHITE,
    BG_BLUE, BG_DARK,
)


# ── Width of the card ─────────────────────────────────────────────────────────
WIDTH = 54


def _line(text: str = "", pad: bool = True) -> str:
    """Wrap *text* in the card's side borders."""
    inner = f"  {text}"
    # Strip ANSI for length calculation
    visible = _strip_ansi(inner)
    spaces  = WIDTH - 2 - len(visible)
    spaces  = max(0, spaces)
    return f"{CYAN}│{RESET}{inner}{' ' * spaces}{CYAN}│{RESET}"


def _strip_ansi(s: str) -> str:
    import re
    return re.sub(r"\x1b\[[0-9;]*m", "", s)


def _sep(char: str = "─") -> str:
    return f"{CYAN}├{'─' * WIDTH}┤{RESET}"


def _top() -> str:
    return f"{CYAN}┌{'─' * WIDTH}┐{RESET}"


def _bottom() -> str:
    return f"{CYAN}└{'─' * WIDTH}┘{RESET}"


def _header(location: str, icon: str, description: str) -> list:
    loc_str  = f"{BOLD}{WHITE}{location}{RESET}"
    desc_str = f"{DIM}{description}{RESET}"
    icon_str = f" {icon}"
    return [
        _top(),
        _line(),
        _line(f"{icon_str}  {loc_str}"),
        _line(f"    {desc_str}"),
        _line(),
    ]


def _temp_block(temp, feels, unit, temp_max, temp_min) -> list:
    big   = f"{BOLD}{YELLOW}{temp}{unit}{RESET}"
    feels_str = f"{DIM}Feels like {RESET}{WHITE}{feels}{unit}{RESET}"
    range_str = f"{DIM}H:{RESET}{RED}{temp_max}{unit}{RESET}  {DIM}L:{RESET}{BLUE}{temp_min}{unit}{RESET}"
    return [
        _sep(),
        _line(f"  🌡  {big}          {feels_str}"),
        _line(f"       {range_str}"),
        _line(),
    ]


def _details(humidity, wind_kmph, wind_dir, visibility, uv_index, pressure) -> list:
    h  = f"{CYAN}💧 Humidity   {RESET}{WHITE}{humidity}%{RESET}"
    w  = f"{CYAN}💨 Wind       {RESET}{WHITE}{wind_kmph} km/h {wind_dir}{RESET}"
    v  = f"{CYAN}👁  Visibility {RESET}{WHITE}{visibility} km{RESET}"
    uv = f"{CYAN}☀️  UV Index   {RESET}{WHITE}{uv_index}{RESET}"
    p  = f"{CYAN}🔵 Pressure   {RESET}{WHITE}{pressure} hPa{RESET}"
    return [
        _sep(),
        _line(h),
        _line(w),
        _line(v),
        _line(uv),
        _line(p),
        _line(),
    ]


def _sun(sunrise, sunset) -> list:
    sr = f"{YELLOW}🌅 Sunrise  {RESET}{WHITE}{sunrise}{RESET}"
    ss = f"{MAGENTA}🌇 Sunset   {RESET}{WHITE}{sunset}{RESET}"
    return [
        _sep(),
        _line(sr),
        _line(ss),
        _line(),
    ]


def _tomorrow(t_max, t_min, t_desc, unit) -> list:
    if t_max is None:
        return []
    icon  = "🔮"
    temps = f"{RED}{t_max}{unit}{RESET} / {BLUE}{t_min}{unit}{RESET}"
    desc  = f"{DIM}{t_desc}{RESET}" if t_desc else ""
    return [
        _sep(),
        _line(f"{icon}  {BOLD}Tomorrow{RESET}   {temps}   {desc}"),
        _line(),
    ]


def _footer() -> list:
    src = f"{DIM}  Data: wttr.in  •  weather-cli v1.0.0{RESET}"
    return [
        _sep(),
        _line(src),
        _bottom(),
    ]


# ── Public API ────────────────────────────────────────────────────────────────

def display_weather(data: dict) -> None:
    lines = []
    lines += _header(data["location"], data["icon"], data["description"])
    lines += _temp_block(
        data["temp_c"], data["feels_like"], data["unit"],
        data["temp_max"], data["temp_min"]
    )
    lines += _details(
        data["humidity"], data["wind_kmph"], data["wind_dir"],
        data["visibility"], data["uv_index"], data["pressure"]
    )
    lines += _sun(data["sunrise"], data["sunset"])
    lines += _tomorrow(
        data.get("tomorrow_max"), data.get("tomorrow_min"),
        data.get("tomorrow_desc"), data["unit"]
    )
    lines += _footer()

    print()
    for line in lines:
        print(line)
    print()


def display_error(message: str) -> None:
    print(f"\n  {RED}{BOLD}✖  Error:{RESET}  {message}\n")
