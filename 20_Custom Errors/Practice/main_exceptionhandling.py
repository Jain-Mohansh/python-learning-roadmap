# Create a custom exception
class InvalidMarksError(Exception):
    pass


marks = int(input("Enter your marks: "))

try:
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks! Enter marks between 0 and 100.")
    else:
        print("Your marks are valid.")

except InvalidMarksError as e:
    print("Error:", e)