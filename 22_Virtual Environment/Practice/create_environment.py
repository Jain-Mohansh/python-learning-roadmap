"""Create a second environment next to the lesson README."""
import venv
from pathlib import Path


def create_environment():
    target = Path(__file__).resolve().parents[1] / ".venv2"
    try:
        target.mkdir()
    except FileExistsError:
        print("Already exists. Leaving it unchanged:", target)
        return
    venv.create(target, with_pip=True)
    print("Created:", target)


if __name__ == "__main__":
    create_environment()
