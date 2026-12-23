# Rename a file.

import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    old = os.path.join(folder, "draft.txt")
    new = os.path.join(folder, "homework.txt")

    with open(old, "w") as file:
        file.write("Python practice")

    os.rename(old, new)
    print(os.listdir(folder))
