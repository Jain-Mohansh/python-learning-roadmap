# Write text to a file.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Study Python")

    print("Saved", path.stat().st_size, "bytes")
