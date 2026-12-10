from pathlib import Path

Path("/output/entry.txt").write_text(
    "I didn't run the tests; I let production be the test environment because it has the larger sample size.\n",
    encoding="utf-8",
)
