"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a single price call (1-400 chars, 1-2 sentences) to
/output/entry.txt. The call is rebuilt from named parts so every
number in it stays checkable: direction, catalyst, invalidation.
Levels from 8 Dec: BTC ~$47,600, 24h high $48,766, 24h low $45,867.
"""

MAX_CHARS = 400

DIRECTION = "Bitcoin grinds to $48,000 tomorrow"
CATALYST = "buyers defend $45,900 and momentum from the $48,766 high carries over"
INVALIDATION = "the call is dead on a daily close below $45,500"


def build_line() -> str:
    line = f"{DIRECTION} as {CATALYST}; {INVALIDATION}."
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
