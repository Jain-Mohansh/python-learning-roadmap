# Calculate factorial using a loop

num = int(input('Enter the number to find the factorial : '))
if num < 0:
    print('Factorial is not defined for negative numbers.')
else:
    factorial = 1
    for i in range(num, 1, -1):
        factorial *= i
    print(factorial)
