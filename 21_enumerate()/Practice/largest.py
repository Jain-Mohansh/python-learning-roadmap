# Find the index of the largest number using enumerate().


numbers = [10, 25, 5, 40, 15]

largest = max(numbers)

for index, num in enumerate(numbers):
    if num == largest:
        print("Largest number:", largest)
        print("Index:", index)