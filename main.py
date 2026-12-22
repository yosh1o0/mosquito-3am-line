"""One line from the mosquito that found you at 3 a.m., written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "3 a.m., behind your left ear by the pillow: I found the one spot you can't scratch in your sleep."
# - "It's 3 a.m. by the headboard, and your ankle was the only part not under the duvet — mine now."
# - "3 a.m., ceiling corner to left ankle: you left a buffet uncovered and I booked the table."
# Critique: the gate needs the time, a place in the room and the bite spot inside 100 characters. The first wastes characters, the third's buffet is good but its place is vague; revision keeps the headboard and ankle and borrows the booking joke.
LINE = '3 a.m. by the headboard: your ankle slipped out from the duvet, so I booked it for dinner.'


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
