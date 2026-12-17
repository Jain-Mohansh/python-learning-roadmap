# 13. PEP 8

[← Docstrings](../12_Docstrings/) · [Course index](../README.md#topic-index) · [Recursion →](../14_Recursion/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**PEP 8** is the style guide for Python code. PEP stands for Python Enhancement Proposal. It gives conventions for writing code that other people can read and maintain.

## What you’ll practise

Distinguish a syntax error from a style issue and improve a short program without changing its output.

## Which rules does Python enforce?

**Syntax** determines whether Python can understand the program. **Style** affects how easily people can read it. Python uses indentation to group statements. PEP 8 recommends four spaces for each indentation level.

| Situation | What happens? |
| --- | --- |
| No indented body after an `if` statement | Python raises an indentation error. |
| A consistently indented block uses two spaces | It can run, though four spaces are recommended. |
| A variable is named `x` | The name is legal. A more specific name can explain what the value represents. |

When you edit an existing project, follow its established conventions where they differ from general guidance.

## Read the original calculation

This program runs. Can you tell what the numbers represent?

```python
a=6
b=25
print(a*b)
```

**Output**

```text
150
```

The calculation is clear. The purpose of the calculation is harder to see.

## Make the units visible

The same calculation gives the cost of six notebooks.

```python
notebook_count = 6
price_in_rupees = 25
print(notebook_count * price_in_rupees)
```

**Output**

```text
150
```

The names explain the numbers. Spaces around the operators make it easier to see where each expression starts and ends.

## Lay out a longer expression

A stationery bill includes pencils as well. Parentheses let you split the calculation across lines.

```python
def bill_total(notebooks, pencils):
    return (
        notebooks * 25
        + pencils * 5
    )


print(bill_total(6, 2))
```

**Output**

```text
160
```

The indented return belongs to the function. The print starts at the left margin and runs outside it. Check the answer by adding ₹10 for two pencils to ₹150 for six notebooks.

## Common mistakes

> [!WARNING]
> Avoid mixing tabs and spaces for indentation. Use your editor’s spaces setting. When you tidy a program, test it with the same inputs before and after the change.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `total_marks` | Use lowercase words separated by underscores for variables and functions. |
| `StudentRecord` | Use capitalised words together for class names. |
| `MAX_MARKS` | Use uppercase words and underscores for constants. |
| Line length | PEP 8 generally recommends up to 79 characters for code and 72 for flowing comments and docstrings. |
| Blank lines | Separate top-level function and class definitions with two blank lines. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

- [ ] [Practice proper indentation](./Practice/Practice%20proper%20indentation.py)
- [ ] [Use meaningful variable names](./Practice/Use%20meaningful%20variable%20names.py)
- [ ] [Use spaces around operators](./Practice/Use%20spaces%20around%20operators.py)
- [ ] [Use blank lines between functions](./Practice/Use%20blank%20lines%20between%20functions.py)
- [ ] [Use lowercase names for variables/functions](./Practice/Use%20lowercase%20names%20for%20variables%20or%20functions.py)
- [ ] [Use `PascalCase` for classes](./Practice/Use%20PascalCase%20for%20classes.py)
- [ ] [Keep lines reasonably short](./Practice/Keep%20lines%20reasonably%20short.py)
- [ ] Rewrite one old project according to PEP 8 *(Independent practice)*

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Why do we follow a style guide?</summary>

Consistent layout helps readers recognise names and blocks quickly, especially when several people edit the same file.

</details>

<details>
<summary>Does PEP 8 affect the answer to a calculation?</summary>

Changing spaces around an operator normally leaves the result alone. Changing block indentation can change which code runs.

</details>

<details>
<summary>Are spaces required around every equals sign?</summary>

Use spaces in `marks = 90`. Omit them in an ordinary keyword argument such as `print("Hi", end="!")`.

</details>

Further reading · [PEP 8, Style Guide for Python Code](https://peps.python.org/pep-0008/)

---

[← Docstrings](../12_Docstrings/) · [Course index](../README.md#topic-index) · [Recursion →](../14_Recursion/)
