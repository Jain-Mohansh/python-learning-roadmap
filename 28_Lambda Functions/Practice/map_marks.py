# Use lambda with map().

marks = [38, 40, 75]
updated = map(lambda mark: mark + 2, marks)

print(list(updated))
