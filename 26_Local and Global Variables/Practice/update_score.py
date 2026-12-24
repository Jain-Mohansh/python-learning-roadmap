# Modify a global variable inside a function.

score = 40


def add_runs(runs):
    global score
    score += runs


add_runs(6)
add_runs(1)
print("Score:", score)
