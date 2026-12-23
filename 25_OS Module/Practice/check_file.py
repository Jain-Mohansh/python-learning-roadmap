# Check whether a file exists.

import os

name = input("Enter a file path: ")

if os.path.isfile(name):
    print("File found")
else:
    print("File not found")
