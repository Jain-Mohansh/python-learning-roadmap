# Create a custom exception for invalid marks

class InvalidMarksError(Exception):
    pass

marks = int(input("Enter your marks: "))

if marks >= 0 and marks <= 100:
    print("Your marks are valid")
else:
    raise InvalidMarksError("Invalid marks! Please enter marks between 0 and 100.")