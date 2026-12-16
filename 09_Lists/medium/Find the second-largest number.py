# Find the second-largest number
number = [23, 67, 12, 89, 45, 51, 34, 76, 10, 95, 48, 62, 39, 81, 27]
print(number)
number = sorted(set(number))
print(number)

if len(number) < 2:
    print('At least two different numbers are required.')
else:
    second_largest = number[-2]
    print(f'Second Largest : {second_largest}')
