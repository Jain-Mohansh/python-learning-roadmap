# Create an invalid age error and use it

class InvalidAgeError(Exception):
    pass

age = int(input("Enter your age: "))

if age >= 18:
    print("Your age is valid")
else:
    raise InvalidAgeError("Your age is invalid, please add a valid age.")