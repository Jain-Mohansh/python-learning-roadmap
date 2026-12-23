# List files in a directory.

import os

for name in sorted(os.listdir(".")):
    if os.path.isfile(name):
        print(name)
