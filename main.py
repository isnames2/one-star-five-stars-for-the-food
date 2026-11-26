"""One Star, Five Stars for the Food — make.fun text entry.

Writes a single sentence: an alien tourist's one-star review of Earth
that still compliments the food. Pure Python standard library.
"""

import os
from pathlib import Path

ENTRY = (
    # Gate: 1-200 characters, one sentence. This line is 151 characters.
    "One star for a planet where humans stare at glowing rectangles "
    "all day and call it 'work', but the street noodles were so good "
    "I missed my flight home."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
