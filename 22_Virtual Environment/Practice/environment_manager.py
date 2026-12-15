"""Bonus exercise. Run this script from the activated environment."""
import platform
import subprocess
import sys
from pathlib import Path

from create_environment import create_environment


def main():
    while True:
        print("\n1. Create .venv2\n2. Check interpreter\n3. Python version")
        print("4. List packages\n5. Export snapshot.txt\n6. Exit")
        choice = input("Choice: ").strip()
        pip = [sys.executable, "-m", "pip"]
        try:
            if choice == "1":
                create_environment()
            elif choice == "2":
                print(sys.executable, "Virtual:", sys.prefix != sys.base_prefix)
            elif choice == "3":
                print(platform.python_version())
            elif choice == "4":
                subprocess.run(pip + ["list"], check=True)
            elif choice == "5":
                if sys.prefix == sys.base_prefix:
                    print("Run this script inside a virtual environment first.")
                    continue
                data = subprocess.check_output(pip + ["freeze"])
                path = Path(__file__).resolve().parents[1] / "snapshot.txt"
                if path.exists() and input("Replace snapshot.txt? [y/N] ").lower() != "y":
                    continue
                path.write_bytes(data)
                print("Saved", path)
            elif choice == "6":
                break
            else:
                print("Enter a number from 1 to 6.")
        except (OSError, subprocess.CalledProcessError) as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
