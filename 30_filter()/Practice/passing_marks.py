# Combine filter() with lambda.

marks = [39, 40, 72, 18]
passed = filter(lambda mark: mark >= 40, marks)
print(list(passed))
