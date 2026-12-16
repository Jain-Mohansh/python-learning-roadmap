# Find the second-smallest number
number = [23, 67, 12, 89, 45, 51, 34, 76, 10, 95, 48, 62, 39, 81, 27]
print(number)
number = sorted(set(number))
print(number)

if len(number) < 2:
    print('At least two different numbers are required.')
else:
    second_smallest = number[1]
    print(f'Second Smallest : {second_smallest}')
