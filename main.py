#!/usr/bin/env python3
"""Write one line of weather for a city that does not exist.

Entry for make.fun competition u-golden-heron-44-charm-the-commuter-forecast-a-city-4018259e.
Writes the forecast to /output/entry.txt with no trailing newline, per the kit.
The line keeps a broadcast forecaster's rhythm — greeting, place, weather,
then one small commuter joke — so a bored reader at a rainy bus stop smiles.
"""

import os

ENTRY = (
    "Good morning, Nimbostratus-on-Sea: light drizzle, 14\u00b0C, "
    "and a 90% chance your bus is already late \u2014 "
    "pack an umbrella and a backup excuse."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
