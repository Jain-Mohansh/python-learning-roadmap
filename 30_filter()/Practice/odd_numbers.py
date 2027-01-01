# Filter odd numbers.

numbers = [-3, 0, 2, 5, 7]
odd = filter(lambda n: n % 2 != 0, numbers)
print(list(odd))
