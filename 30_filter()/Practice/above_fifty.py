# Filter numbers greater than 50.

numbers = [49, 50, 51, 80, 51]
result = filter(lambda n: n > 50, numbers)
print(list(result))
