# Create a calculator and run the examples only when this file runs directly.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


if __name__ == "__main__":
    print("Sum:", add(12, 4))
    print("Difference:", subtract(12, 4))
    print("Product:", multiply(12, 4))
    print("Quotient:", divide(12, 4))
