# Use lambda with filter().

marks = [38, 40, 75]
passed = filter(lambda mark: mark >= 40, marks)

print(list(passed))
