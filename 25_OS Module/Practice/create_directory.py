# Create a directory.

import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = os.path.join(folder, "Notes")
    os.mkdir(path)
    print(os.listdir(folder))
