from pathlib import Path


JOKE = (
    "After HR put 'team morale' on the expense form, "
    "I booked my manager a one-way ticket."
)
OUTPUT_DIR = Path("/output")

(OUTPUT_DIR / "entry.txt").write_text(JOKE, encoding="utf-8")
