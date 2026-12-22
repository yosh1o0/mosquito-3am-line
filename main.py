"""The mosquito that found you at 3 a.m.: one line (<= 100 characters).

The line must name the time, the place in the room, and the bite spot.

Draft candidates:
  1. 3 a.m. by your pillow, I bit your ankle because the rest of you
     was already taken by the blanket.
  2. 3:07 a.m. at the headboard, I bit your earlobe -- ankle was
     booked, this seat has surround sound.
  3. 3:12 a.m., ceiling corner above the bed: your left wrist was
     the only table not covered by blanket.
"""

import os
from pathlib import Path

# Revision: candidate 1 names time/place/bite but the blanket line is
# generic. Candidate 2 keeps all three required details (3:07 a.m.,
# headboard, earlobe) with a sharper premise: the ankle was "booked"
# and the earlobe seat has surround sound.
TEXT = (
    "3:07 a.m. at the headboard, I bit your earlobe — ankle was "
    "booked, this seat has surround sound."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
