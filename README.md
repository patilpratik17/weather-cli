# 🌤 weather-cli

> Beautiful terminal weather reports — powered by [wttr.in](https://wttr.in)

![CI](https://github.com/patilpratik17/weather-cli/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.6%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│  ⛅   Mumbai, India                                  │
│       Partly Cloudy                                  │
│                                                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│    🌡  32°C          Feels like 36°C                 │
│       H: 35°C  L: 27°C                               │
│                                                      │
├──────────────────────────────────────────────────────┤
│                                                      │
│  💧 Humidity    78%                                  │
│  💨 Wind        18 km/h SW                           │
│  👁  Visibility  6 km                                │
│  ☀️  UV Index    8                                    │
│  🔵 Pressure    1008 hPa                             │
│                                                      │
├──────────────────────────────────────────────────────┤
│  🌅 Sunrise   6:34 AM    🌇 Sunset   6:51 PM         │
├──────────────────────────────────────────────────────┤
│  🔮 Tomorrow   34°C / 26°C   Sunny                   │
├──────────────────────────────────────────────────────┤
│    Data: wttr.in  •  weather-cli v1.0.0              │
└──────────────────────────────────────────────────────┘
```

---

## ✨ Features

- **Zero dependencies** — uses Python standard library only
- **Real weather data** — live data via wttr.in (no API key needed!)
- **Beautiful UI** — colored ANSI terminal card with icons
- **Tomorrow's forecast** — max/min + condition
- **Celsius or Fahrenheit** — `--unit f` flag
- **Works anywhere** — Windows, macOS, Linux
- **Installable** — `pip install .` → run `weather London` from anywhere

---

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/weather-cli.git
cd weather-cli

# Run immediately — no install needed!
python main.py Mumbai
python main.py "New York"
python main.py London --unit f
```

---

## 📦 Install as a Command

```bash
pip install .

# Now use from anywhere:
weather Tokyo
weather Paris --unit f
```

---

## 🎮 Usage

```
usage: weather-cli [-h] [--unit {c,f}] [--version] city [city ...]

🌤  Beautiful terminal weather — powered by wttr.in

positional arguments:
  city              City name (e.g. 'New York', 'Tokyo', 'Mumbai')

options:
  -h, --help        show this help message and exit
  --unit, -u {c,f}  Temperature unit: c = Celsius (default), f = Fahrenheit
  --version, -v     show program's version number and exit

Example:  python main.py London --unit f
```

### Examples

```bash
python main.py Delhi
python main.py "Los Angeles" --unit f
python main.py Sydney -u c
python main.py "São Paulo"
```

---

## 📁 Project Structure

```
weather-cli/
│
├── main.py                    # Entry point
│
├── weather_cli/               # Main package
│   ├── __init__.py
│   ├── app.py                 # CLI arg parsing & orchestration
│   ├── api.py                 # Fetch & parse weather data
│   ├── display.py             # Terminal rendering (ANSI)
│   ├── colors.py              # ANSI color constants
│   └── utils.py               # Pure helper functions
│
├── tests/                     # Unit tests (pytest)
│   ├── test_utils.py
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── ci.yml             # GitHub Actions CI
│
├── setup.py                   # Makes it pip-installable
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🧪 Running Tests

```bash
pip install pytest
python -m pytest tests/ -v
```

---

## 🛠️ How It Works

| Layer | File | Responsibility |
|-------|------|----------------|
| Entry | `main.py` | Calls `run()` |
| CLI | `app.py` | Parses args, converts units |
| Data | `api.py` | Fetches & normalises wttr.in JSON |
| View | `display.py` | Renders the terminal card |
| Style | `colors.py` | ANSI constants |
| Helpers | `utils.py` | Pure conversion functions |

**No frameworks. No magic. Clean separation of concerns.**

---

## 🤝 Contributing

1. Fork the repo
2. Create a branch: `git checkout -b feature/amazing-feature`
3. Commit: `git commit -m "Add amazing feature"`
4. Push: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## ⭐ Support

If you found this useful, drop a **⭐ star** on GitHub — it helps a lot!
