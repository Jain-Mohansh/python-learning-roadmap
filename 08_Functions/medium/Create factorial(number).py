# Create factorial(number)

def factorial(a):
    if a < 0:
        raise ValueError('Enter a non-negative integer.')

    fact = 1
    for i in range(1,a+1):
        fact *= i
    return fact

print(factorial(5))
