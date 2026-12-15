"""Check which interpreter runs this file."""
import sys

print("Python location:", sys.executable)
print("Using a virtual environment:", sys.prefix != sys.base_prefix)
