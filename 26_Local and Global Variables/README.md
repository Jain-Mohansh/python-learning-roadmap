# 26. Local and Global Variables

[← OS Module](../25_OS%20Module/) · [Course index](../README.md#topic-index) · [File I/O →](../27_File%20IO/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**Scope** tells you where Python can find a name in your code.

- A **local variable** belongs to a function call. A function’s parameters are local too.
- A **global variable** belongs to a module. In a Python file, a variable you create outside all functions and classes is global to that file.

## What you’ll practise

Keep score in a cricket match. Predict which value Python prints inside a function, then check whether the score changed outside it.

## Can two variables have the same name?

The team has scored 40 runs. Inside the function, we assign 6 to `score`. What will the last line print?

```python
score = 40


def show_score():
    score = 6
    print("Inside:", score)


show_score()
print("Outside:", score)
```

**Output**

```text
Inside: 6
Outside: 40
```

The assignment inside `show_score()` creates a local `score`. It hides the global name while the function runs. This is called **shadowing**. The team’s score is still 40.

## Read a global variable

```python
target = 120


def runs_needed(score):
    return max(0, target - score)


print("Runs needed:", runs_needed(95))
```

**Output**

```text
Runs needed: 25
```

The function gets `score` as a parameter and reads `target` from the module. Reading it requires no `global` statement. Try a score of 125. The call to `max()` keeps the runs needed at zero once the team has won.

## Update the team’s score

A batter hits a six and then takes a single. This time we want both calls to update the same score.

```python
score = 40


def add_runs(runs):
    global score
    score += runs


add_runs(6)
add_runs(1)
print("Score:", score)
```

**Output**

```text
Score: 47
```

| Step | Global score |
| --- | ---: |
| Start | 40 |
| After `add_runs(6)` | 46 |
| After `add_runs(1)` | 47 |

The line `global score` tells Python that assignments to `score` in this function should update the module’s variable.

## What if we have two teams?

If every call changes one shared score, it is easy to add runs to the wrong team. Pass the current score into the function and return the new value.

```python
# A shared score can mix up two teams. Return each team's new score separately.
def add_runs(score, runs):
    return score + runs


team_a = 40
team_b = 32

team_a = add_runs(team_a, 6)
print("Team A:", team_a)
print("Team B:", team_b)
```

**Output**

```text
Team A: 46
Team B: 32
```

**Try it yourself.** Before the two print statements, add `team_b = add_runs(team_b, 4)`. Team B should reach 36 while Team A stays on 46.

## Run the examples

Open a terminal in [Practice](./Practice/). Run `py same_name.py` on Windows or `python3 same_name.py` on macOS or Linux. Replace the filename to try the other exercises.

## Common mistakes

> [!WARNING]
> Remove `global score` from [update_score.py](./Practice/update_score.py) and the first call raises `UnboundLocalError`. The assignment makes `score` local, but `score += runs` needs its old value before it can add anything.

- Trying to print `runs` outside [show_runs()](./Practice/local_variable.py) raises `NameError` because that name exists only inside the function.
- In the two-team example, calling `add_runs(team_a, 6)` alone discards the result. Assign it back to `team_a`.

## Quick revision

| Inside a function | What happens |
| --- | --- |
| `print(target)` | Reads the module’s target if there is no local or enclosing target. |
| `score = 6` | Creates or updates a local name by default. |
| `global score` | Makes assignments to score use the module’s name. |
| `return score + runs` | Gives the caller a new value to use. |

## Practice questions

> [!TIP]
> Predict the output before running each file. For the last task, explain how the two scores stay separate.

- [ ] [Create a local variable](./Practice/local_variable.py)
- [ ] [Create a global variable](./Practice/global_variable.py)
- [ ] [Access a global variable inside a function](./Practice/read_global.py)
- [ ] [Create a local variable with the same name as a global variable](./Practice/same_name.py)
- [ ] [Use the `global` keyword](./Practice/global_keyword.py)
- [ ] [Modify a global variable inside a function](./Practice/update_score.py)
- [ ] [Explain why excessive global variables can be problematic](./Practice/return_score.py)

## Theory and viva questions

<details>
<summary>Does every function call share the same local variables?</summary>

No. Each call has its own local names. In the two-team example, each call gets its own score and runs.

</details>

<details>
<summary>Does global mean every Python file can use the name directly?</summary>

No. A global name belongs to its module. If a file called `match_scores.py` defines `target`, another file can use `import match_scores` and read `match_scores.target`.

</details>

<details>
<summary>Why can too many global variables make debugging difficult?</summary>

Several functions can change the same value. If the score is wrong, you may have to trace every call that changed it. Returning a result makes it easier to see which team received the runs.

</details>

---

[← OS Module](../25_OS%20Module/) · [Course index](../README.md#topic-index) · [File I/O →](../27_File%20IO/)
