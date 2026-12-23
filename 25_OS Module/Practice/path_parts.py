# Practice using os.path.

import os

path = os.path.join("Notes", "maths.txt")

print("Folder:", os.path.dirname(path))
print("File:", os.path.basename(path))
print("Extension:", os.path.splitext(path)[1])
