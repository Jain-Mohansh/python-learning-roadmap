# Find how many boxes are needed for 42 notebooks if each box holds 10.

import math as m

notebooks = 42
capacity = 10

print(m.ceil(notebooks / capacity))
