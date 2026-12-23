# Build a basic command-line file explorer.

import os

def explore():
    current = os.getcwd()

    while True:
        print("Folder:", current)
        print("1. List  2. Open folder  3. Go up  4. Search  5. File size  6. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1" or choice == "4":
                search = ""
                if choice == "4":
                    search = input("Search by name: ").lower()

                found = False
                for name in sorted(os.listdir(current)):
                    if search in name.lower():
                        path = os.path.join(current, name)
                        if os.path.isdir(path):
                            print("[Folder]", name)
                        else:
                            print("[File]", name)
                        found = True

                if not found:
                    print("No entries found")

            elif choice == "2":
                name = input("Folder name: ")
                path = os.path.join(current, name)
                if name and os.path.isdir(path):
                    os.listdir(path)
                    current = os.path.abspath(path)
                else:
                    print("Folder not found")

            elif choice == "3":
                current = os.path.dirname(current)

            elif choice == "5":
                name = input("File name: ")
                path = os.path.join(current, name)
                if os.path.isfile(path):
                    print("Size:", os.path.getsize(path), "bytes")
                else:
                    print("File not found")

            elif choice == "6":
                break

            else:
                print("Invalid option")

        except OSError as error:
            print("Cannot access this path:", error)


if __name__ == "__main__":
    explore()
