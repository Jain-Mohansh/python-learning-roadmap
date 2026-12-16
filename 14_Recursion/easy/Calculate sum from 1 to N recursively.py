# Calculate sum from 1 to N recursively

def sum_numbers(n):
    if n < 0:
        raise ValueError('Enter a non-negative integer.')


    if n == 0:
        return 0

    return n + sum_numbers(n-1)

print(sum_numbers(5))
