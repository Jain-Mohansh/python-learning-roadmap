# Use the global keyword.

score = 40


def reset_score():
    global score
    score = 0


print("Before:", score)
reset_score()
print("After:", score)
