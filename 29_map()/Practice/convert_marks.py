# Convert numeric strings to integers.

marks = ["72", "85", "90"]
scores = list(map(int, marks))

print(scores)
print("Total:", sum(scores))
