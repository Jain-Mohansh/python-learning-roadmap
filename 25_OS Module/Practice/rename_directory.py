# Rename a directory.

import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    old = os.path.join(folder, "Notes")
    new = os.path.join(folder, "Python Notes")

    os.mkdir(old)
    os.rename(old, new)
    print(os.listdir(folder))
