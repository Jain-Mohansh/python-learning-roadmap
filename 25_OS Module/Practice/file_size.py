# Get file size.

import os

path = input("Enter a file path: ")

try:
    if os.path.isfile(path):
        print("Size:", os.path.getsize(path), "bytes")
    else:
        print("File not found")
except OSError as error:
    print("Could not read the size:", error)
