# Create a notes application using files.

from pathlib import Path

folder = Path(__file__).resolve().parents[1] / "practice_data"
folder.mkdir(exist_ok=True)
path = folder / "notes.txt"

while True:
    choice = input("1. Add note  2. Read notes  3. Exit: ")

    if choice == "1":
        note = input("Note: ").strip()
        if note:
            with open(path, "a", encoding="utf-8") as file:
                file.write(note + "\n")
            print("Saved")
        else:
            print("Enter a note")
    elif choice == "2":
        if path.exists():
            print(path.read_text(encoding="utf-8"), end="")
        else:
            print("No notes yet")
    elif choice == "3":
        break
    else:
        print("Invalid option")
