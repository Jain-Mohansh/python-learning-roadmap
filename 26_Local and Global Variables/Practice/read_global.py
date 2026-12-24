# Access a global variable inside a function.

target = 120


def runs_needed(score):
    return max(0, target - score)


print("Runs needed:", runs_needed(95))
