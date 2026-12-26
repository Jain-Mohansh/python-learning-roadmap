# Search for a word in a file.

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"
    path.write_text('Python is fun.\nI like Python.\n', encoding="utf-8")

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    word = input("Search for a word: ").strip().lower()
    words = text.lower().replace(".", "").split()
    print("Matches:", words.count(word))
