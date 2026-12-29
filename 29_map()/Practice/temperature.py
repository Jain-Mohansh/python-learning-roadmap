# Convert Celsius to Fahrenheit using map().

def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


temperatures = [0, 25, 100]
print(list(map(to_fahrenheit, temperatures)))
