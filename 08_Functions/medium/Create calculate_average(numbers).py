# Create calculate_average(numbers)

def calculate_average(*args):
    if len(args) == 1 and isinstance(args[0], (list, tuple)):
        args = args[0]
    if not args:
        raise ValueError('Enter at least one number.')

    summ = 0
    for i in args:
        summ += i
    average = summ / len(args)
    return(average)


print(calculate_average(2,2))
