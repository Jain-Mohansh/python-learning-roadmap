# Build a file-based contact manager.

import csv
from pathlib import Path

folder = Path(__file__).resolve().parents[1] / "practice_data"
folder.mkdir(exist_ok=True)
path = folder / "contacts.csv"
records = []

if path.exists():
    with open(path, "r", newline="", encoding="utf-8") as file:
        records = list(csv.reader(file))

while True:
    choice = input("1. Add  2. View  3. Search  4. Exit: ")

    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        record = [name, phone]
        if "" in record:
            print("Fill in all fields")
            continue
        if not phone.isdecimal():
            print("Enter digits only")
            continue

        with open(path, "a", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(record)
        records.append(record)
        print("Saved")

    elif choice == "2":
        if not records:
            print("No records yet")
        for row in records:
            print(" | ".join(row))

    elif choice == "3":
        query = input("Search: ").strip().lower()
        found = False
        for row in records:
            if query and any(query in field.lower() for field in row):
                print(" | ".join(row))
                found = True
        if not found:
            print("No match")

    elif choice == "4":
        break
    else:
        print("Invalid option")
