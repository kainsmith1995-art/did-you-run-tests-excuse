from pathlib import Path

Path("/output/entry.txt").write_text(
    "I didn't run the tests—I shipped the code first so the failures could arrive as a surprise feature.\n",
    encoding="utf-8",
)
