"""Write the one-line entry for the make.fun competition.

Competition: AI Stocks or Bitcoin: One Line, One Year Out
"""

from pathlib import Path

ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: AI must earn back a "
    "trillion-dollar capex mountain, while fixed-supply Bitcoin only needs "
    "liquidity to return."
)


def main() -> None:
    # Self-checks: one line, within the limit, naming both sides and the horizon.
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 characters, got {len(ENTRY)}"
    assert "AI stocks" in ENTRY, "entry must name AI stocks"
    assert "Bitcoin" in ENTRY, "entry must name Bitcoin"
    assert "next 12 months" in ENTRY, "entry must state the 12-month horizon"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
