# 12. Docstrings

[← F-Strings](../11_F-Strings/) · [Course index](../README.md#topic-index) · [PEP 8 →](../13_PEP%208/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **docstring** is a string literal placed as the first statement in a module, function, class or method. It explains what that piece of code does. Python makes it available through `__doc__`.

## What you’ll practise

Write a useful summary, explain inputs and return values, and read documentation from Python.

## How is a docstring different from a comment?

A **module** is usually a Python file. A **class** defines a kind of object, and a **method** is a function defined inside a class. You can practise docstrings on functions now and revisit class examples when you learn classes.

| Feature | Comment | Docstring |
| --- | --- | --- |
| How to write it | Start with `#` | Conventionally use triple double quotes |
| Where to put it | Near the line it explains | First statement of the object being documented |
| Who uses it? | A reader following the implementation | A caller who wants to know how to use the code |
| Available through `help()` as a docstring? | No | Yes |

A useful summary tells the caller what the result means. Include the unit when a number could mean more than one thing.

## Read a function’s summary

Could someone tell whether this function returns hours or minutes from its name alone?

```python
def duration(periods):
    """Return the total minutes for 40-minute periods."""
    return periods * 40


print(duration.__doc__)
print(duration(3))
```

**Output**

```text
Return the total minutes for 40-minute periods.
120
```

The first line comes from the documentation. The second comes from calling the function. Try `help(duration)` in the Python shell after defining it to see its signature and summary together.

## Explain an assumption

A percentage calculation needs a positive maximum score. Make that requirement visible to the caller.

```python
def percentage(score, maximum):
    """Return the score as a percentage.

    The maximum must be greater than zero.
    """
    return score / maximum * 100


print(percentage(18, 20))
```

**Output**

```text
90.0
```

A docstring describes the rule. The code still needs a separate check if you want to reject invalid input with a custom message.

## Spot the misplaced string

What does Python store if an assignment comes first?

```python
def double(n):
    result = n * 2
    """Return twice the number."""
    return result


print(double.__doc__)
```

**Output**

```text
None
```

Move the string above the assignment and run the example again. It now qualifies as the function’s docstring.

## Common mistakes

> [!WARNING]
> Triple quotes alone do not make a docstring. Put the summary first and keep it up to date when the code changes.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `func.__doc__` | Read the stored documentation directly. |
| `help(func)` | Show help for the function. |
| `func()` | Call the function if it requires no arguments. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

- [ ] [Add a docstring to a function](./Practice/Add%20a%20docstring%20to%20a%20function.py)
- [ ] [Document function parameters](./Practice/Document%20function%20parameters.py)
- [ ] [Document a function's return value](./Practice/Document%20a%20function%27s%20return%20value.py)
- [ ] [Add a docstring to a class](./Practice/Add%20a%20docstring%20to%20a%20class.py)
- [ ] [Add docstrings to methods](./Practice/Add%20docstrings%20to%20methods.py)
- [ ] [View your docstring using `help()`](./Practice/View%20your%20docstring%20using%20help%28%29.py)

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Must every docstring use triple quotes?</summary>

No. A one-line string can also qualify. Triple double quotes are the usual convention and work for multiple lines.

</details>

<details>
<summary>Does a docstring run when I call the function?</summary>

Python stores it as documentation. Calling the function does not print the docstring automatically.

</details>

<details>
<summary>What belongs in a longer docstring?</summary>

Explain the purpose, inputs, returned result and any important assumptions or errors. Leave out details a caller does not need.

</details>

Further reading · [PEP 257, Docstring Conventions](https://peps.python.org/pep-0257/)

---

[← F-Strings](../11_F-Strings/) · [Course index](../README.md#topic-index) · [PEP 8 →](../13_PEP%208/)
