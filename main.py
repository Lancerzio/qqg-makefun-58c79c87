from pathlib import Path


Path("/output/entry.txt").write_text(
    "After HR said we could expense anything that improved morale, I submitted a one-way train ticket for my boss.",
    encoding="utf-8",
)
