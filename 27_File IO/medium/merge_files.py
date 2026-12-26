# Merge two text files.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text('Python is fun.\nI like Python.\n', encoding="utf-8")

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    second = Path(folder) / "second.txt"
    second.write_text("Try a quiz.", encoding="utf-8")

    merged = Path(folder) / "merged.txt"
    merged.write_text(text + second.read_text(encoding="utf-8"), encoding="utf-8")
    print(merged.read_text(encoding="utf-8"))
