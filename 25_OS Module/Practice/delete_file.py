# Delete a file.

import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = os.path.join(folder, "rough.txt")

    with open(path, "w") as file:
        file.write("Rough work")

    print("Before:", os.listdir(folder))
    os.remove(path)
    print("After:", os.listdir(folder))
