# Calculate sum of digits recursively

def sum_digits(n):

    n = abs(n)
    if n == 0:
        return 0

    return n % 10 + sum_digits(n//10)

print(sum_digits(1234))
