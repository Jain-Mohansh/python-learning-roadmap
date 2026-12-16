# Take "10 20 30 40 50" as input and convert it into [10, 20, 30, 40, 50]
numbers = []
try:
    for i in input('Enter numbers separated by spaces : ').split():
        numbers.append(int(i))
    print(numbers)
except ValueError:
    print('Enter whole numbers only.')
