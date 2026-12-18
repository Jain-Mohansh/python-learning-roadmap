# Create a module to find the total and average marks.

def total(marks):
    return sum(marks)


def average(marks):
    if not marks:
        raise ValueError("Enter at least one mark.")
    return total(marks) / len(marks)
