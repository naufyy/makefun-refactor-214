"""Small Refactor, 214 Files, One Line - entry program.

Writes the winning one-line commit message to /output/entry.txt.
"""
import os

TEXT = "small refactor, 214 files: the code is cleaner and the commit message is the only thing that stayed small"

# The gate allows 1 to 140 characters on a single line; fail loudly if ever edited past it.
assert 1 <= len(TEXT) <= 140 and "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
