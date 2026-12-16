# Calculate x raised to power n recursively

def power(x, n):

    if n < 0:
        return 1 / power(x, -n)

    if n == 0:
        return 1

    return x * power(x, n-1)

print(power(2, 3))
