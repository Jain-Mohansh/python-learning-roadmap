# 23. Import in Python

[← Virtual Environment](../22_Virtual%20Environment/) · [Course index](../README.md#topic-index) · [Main Guard →](../24_Main%20Guard/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **module** is a unit of Python code you can reuse. You can make one by saving functions in a `.py` file. The `import` statement loads a module if needed and gives you a name to use in your program.

## What you’ll practise

Find a square root, roll a die and display today’s date. Then write a module that calculates total and average marks for a report card.

## Three ways to import

Suppose 144 students stand in a square formation. How many students are in each row?

```python
import math

print(math.sqrt(144))
```

**Output**

```text
12.0
```

There are 12 students in each row because 12 × 12 = 144. The dot tells Python to look for `sqrt` inside `math`. The result is a floating-point number, so Python prints `12.0`.

Try each row separately in a fresh Python session.

| Statement | How to call the function | Name available afterwards |
| --- | --- | --- |
| `import math` | `math.sqrt(144)` | `math` |
| `from math import sqrt` | `sqrt(144)` | `sqrt` |
| `import math as m` | `m.sqrt(144)` | `m` |

Use the module name when it helps explain where a function comes from. With `import math as m`, the **alias** `m` is the only name this statement adds.

## Run the examples

Open a terminal in this chapter’s folder. On Windows, run the following command.

```powershell
py Practice/math_module.py
```

On macOS or Linux, use the following command.

```bash
python3 Practice/math_module.py
```

Use the same command with any filename from the practice questions. Python already includes `math`, `random` and `datetime`.

## How many boxes do you need?

You have 42 notebooks and each box holds 10. Four boxes hold 40 notebooks. Where will you keep the remaining two?

```python
import math as m

notebooks = 42
capacity = 10

print(m.ceil(notebooks / capacity))
```

**Output**

```text
5
```

Here, `m` stands for `math`. The division gives `4.2`. The function `ceil()` rounds up to the smallest integer greater than or equal to that value. Try changing 42 to 40. Will you still need five boxes?

## Roll a die and check today’s date

```python
import random
import datetime

print(random.randint(1, 6))
print(datetime.date.today())
```

The first `print()` displays a number from 1 to 6, including both ends. Two rolls can give the same number. The second displays your computer’s local date in `YYYY-MM-DD` format.

## Create your own module

Keep these two files together in `Practice`. First, define a function in [greetings.py](Practice/greetings.py).

```python
def greet(name):
    return f"Namaste, {name}!"
```

Next, use it in [import_greetings.py](Practice/import_greetings.py).

```python
import greetings

print(greetings.greet("Asha"))
```

Run `import_greetings.py`. You should see `Namaste, Asha!`. Change the name and run it again. The greeting changes without editing the function.

## Build a report card

Open [marks_utils.py](Practice/marks_utils.py). This utility module groups two related functions. The average is the total divided by the number of subjects.

```python
def total(marks):
    return sum(marks)


def average(marks):
    if not marks:
        raise ValueError("Enter at least one mark.")
    return total(marks) / len(marks)
```

Now open [import_utils.py](Practice/import_utils.py).

```python
from marks_utils import total, average

marks = [75, 90, 81]
print("Total:", total(marks))
print("Average:", average(marks))
```

**Output**

```text
Total: 246
Average: 82.0
```

**Try it yourself.** Add a fourth mark of 94. Predict both answers before running the program.

<details>
<summary>Check your answer</summary>

The total is 340. Divide by four subjects to get an average of 85.0.

</details>

## Common mistakes

> [!WARNING]
> Avoid naming your files `math.py`, `random.py` or `datetime.py`. Python may import your file when you meant to use the standard library.

| Problem | How to fix it |
| --- | --- |
| `ModuleNotFoundError` for `greetings` | Keep both files in the same folder and check the spelling. Write `import greetings` without the `.py` extension. |
| `NameError` for `sqrt` after `import math` | Call `math.sqrt(144)`. |

## Quick revision

| Statement | What you can use afterwards |
| --- | --- |
| `import greetings` | `greetings.greet("Asha")` |
| `from marks_utils import total` | `total([75, 90, 81])` |
| `import math as m` | `m.ceil(4.2)` |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off when you can explain the result.

- [ ] [Import the `math` module](./Practice/math_module.py)
- [ ] [Import specific functions from `math`](./Practice/specific_functions.py)
- [ ] [Use an import alias](./Practice/import_alias.py)
- [ ] [Import `random`](./Practice/roll_dice.py)
- [ ] [Import `datetime`](./Practice/todays_date.py)
- [ ] [Create your own module](./Practice/greetings.py)
- [ ] [Import your own module](./Practice/import_greetings.py)
- [ ] [Create a utility module](./Practice/marks_utils.py)
- [ ] [Import functions from the utility module](./Practice/import_utils.py)
- [ ] [Understand the difference between `import module` and `from module import function`](./Practice/compare_imports.py)

## Theory and viva questions

<details>
<summary>Does importing a module run its code?</summary>

Yes. Python normally runs the module’s top-level code on the first import in a session. Later imports reuse the loaded module. A function body runs when you call it.

</details>

<details>
<summary>Does from math import sqrt also give you the name math?</summary>

No. That statement gives you the name `sqrt`. Use `import math` if you want to write `math.sqrt(25)`.

</details>

<details>
<summary>How is pip install different from import?</summary>

`pip install` adds a package to a Python environment. `import` lets your program use a module that Python can already find. Python includes `math`, so you can import it straight away.

</details>

---

[← Virtual Environment](../22_Virtual%20Environment/) · [Course index](../README.md#topic-index) · [Main Guard →](../24_Main%20Guard/)
