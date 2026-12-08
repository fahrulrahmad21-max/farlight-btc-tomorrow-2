"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a single price call (1-400 chars, 1-2 sentences) to /output/entry.txt.
Direction + key catalyst + exact invalidation, from 8 Dec levels:
BTC ~$47,600, 24h high $48,766, 24h low $45,867.
"""

LINE = "Bitcoin grinds to $48,000 tomorrow as buyers defend $45,900 and momentum from the $48,766 high carries over; the call is dead on a daily close below $45,500."


def main() -> None:
    assert 1 <= len(LINE) <= 400, f"line is {len(LINE)} chars"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
