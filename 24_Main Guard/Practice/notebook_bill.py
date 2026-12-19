# Find the cost of 3 notebooks and the change from Rs 100.

from calculator import multiply, subtract

cost = multiply(3, 25)
change = subtract(100, cost)

print("Total: Rs", cost)
print("Change: Rs", change)
