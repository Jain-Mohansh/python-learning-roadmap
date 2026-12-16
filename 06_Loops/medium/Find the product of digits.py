# Find the product of digits

num = input('Enter the number to find the product of digits : ')
product = 1
num = num.strip()
if num.startswith(('-', '+')):
    num = num[1:]

if not num.isdecimal():
    print('Enter an integer.')
else:
    for i in num:
        product *= int(i)
    print(product)
