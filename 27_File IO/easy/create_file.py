# Create a text file.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"

    with open(path, "x", encoding="utf-8"):
        pass

    print("Created notes.txt")
