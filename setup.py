

from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="weather-cli",
    version="1.0.0",
    author="Your Name",
    author_email="you@example.com",
    description="🌤 Beautiful terminal weather — powered by wttr.in",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/YOUR_USERNAME/weather-cli",
    packages=find_packages(),
    python_requires=">=3.6",
    install_requires=[],          # zero runtime dependencies!
    entry_points={
        "console_scripts": [
            "weather=main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Utilities",
    ],
)
