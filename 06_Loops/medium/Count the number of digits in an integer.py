# Count the number of digits in an integer
number = int(input('Enter the number : '))
number = abs(number)
digits = 1 if number == 0 else 0
while number > 0:
    number = (number) // 10 
    digits += 1

print(digits)
