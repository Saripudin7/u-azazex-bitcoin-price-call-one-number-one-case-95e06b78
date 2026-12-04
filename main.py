"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to entry.txt.

The forecast is a fixed, reasoned call written at build time from the
market picture on 4 December 2026 (see README.md): after the
quantum-FUD flush from ~$59,500 to a ~$50,855 low, BTC is basing near
$53,000, so an oversold bounce retraces about half the drop toward
$55,000 resistance. The program itself is deterministic: it always
writes the same text, so repeated runs produce identical bytes.

Method: the call is the halfway retracement of the flush, rounded to
the nearest hundred below the $55,000 resistance zone — a bounce
target, not a recovery target — with the flush low as the explicit
invalidation level.
"""

import os

ENTRY = (
    "BTC/USD $54,800 at 21:00 WIB, 5 Dec 2026. After the quantum-FUD "
    "flush from $59,500 to a $50,855 low (-10.5% in 24h), BTC is basing "
    "near $53,000; an oversold bounce retraces about half the drop "
    "toward $55,000 resistance but stalls below it. Invalid if $50,855 "
    "breaks."
)

MAX_CHARS = 280
OUTPUT_FILENAME = "entry.txt"


def validate_entry(text: str) -> None:
    """Gate: the entry must be a single line of 1-280 non-whitespace
    characters, matching the competition's sealed scorer. Fail loudly
    instead of writing an invalid entry."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )


def write_entry(text: str, output_dir: str) -> str:
    """Write the validated entry to entry.txt under output_dir and
    return the path written."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    write_entry(ENTRY, output_dir)


if __name__ == "__main__":
    main()
