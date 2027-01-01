# Filter even numbers.

def is_even(n):
    return n % 2 == 0


numbers = [-4, -1, 0, 3, 6]
even = filter(is_even, numbers)
print(list(even))
