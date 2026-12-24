# Create a local variable with the same name as a global variable.

score = 40


def show_score():
    score = 6
    print("Inside:", score)


show_score()
print("Outside:", score)
