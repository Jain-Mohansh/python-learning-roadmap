# Check whether a directory exists.

import os

path = input("Enter a folder path: ")

if os.path.isdir(path):
    print("Folder found")
else:
    print("Folder not found")
