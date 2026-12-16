# Find the sum of digits
num = input('Enter the number to find the sum of digit : ')
summ = 0
num = num.strip()
if num.startswith(('-', '+')):
    num = num[1:]

if not num.isdecimal():
    print('Enter an integer.')
else:
    for i in num:
        summ += int(i)
    print(summ)
