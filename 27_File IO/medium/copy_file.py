# Copy one file to another.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text('Python is fun.\nI like Python.\n', encoding="utf-8")

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    copy = Path(folder) / "copy.txt"
    copy.write_text(text, encoding="utf-8")
    print(copy.read_text(encoding="utf-8"), end="")
