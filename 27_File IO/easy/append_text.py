# Append text to a file.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text('Python is fun.\nI like Python.\n', encoding="utf-8")

    with open(path, "a", encoding="utf-8") as file:
        file.write("Practise daily.\n")

    print(path.read_text(encoding="utf-8"), end="")
