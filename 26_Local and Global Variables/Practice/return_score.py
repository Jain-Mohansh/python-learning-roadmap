# Explain why excessive global variables can be problematic.

# A shared score can mix up two teams. Return each team's new score separately.
def add_runs(score, runs):
    return score + runs


team_a = 40
team_b = 32

team_a = add_runs(team_a, 6)
print("Team A:", team_a)
print("Team B:", team_b)
