# 05. Match-Case Statements

[← Conditional Statements](../04_Conditional%20Statements/) · [Course index](../README.md#topic-index) · [Loops →](../06_Loops/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **match statement** compares a value with a series of patterns. Each `case` describes a pattern. Python runs the first case that matches. You’ll need **Python 3.10 or newer**.

## What you’ll practise

Build a small menu, group choices that share an answer and handle unexpected input.

## Syntax

```python
choice = 1
match choice:
    case 1:
        print("Start")
    case _:
        print("Try again")
```

## Choose a canteen snack

Suppose a school canteen gives each snack a number.

```python
choice = 2
match choice:
    case 1:
        print("Poha")
    case 2:
        print("Idli")
    case _:
        print("Choose 1 or 2")
```

**Output**

```text
Idli
```

Case 2 matches. Python leaves the statement after printing `Idli`. Try 9 to see the fallback message.

## Find the practice ground

At a sports meet, two games share the same ground. The vertical bar lets either name match.

```python
game = "kabaddi"
match game:
    case "kabaddi" | "kho-kho":
        print("Ground A")
    case "cricket":
        print("Ground B")
    case _:
        print("Ask the games teacher")
```

**Output**

```text
Ground A
```

Change the value to `"kho-kho"` and predict the result. Both games use the same case.

## Read a library menu

Enter the number printed beside the action you want.

```python
print("1. Borrow   2. Return")
choice = input("Choice: ")
match choice:
    case "1":
        print("Borrow a book")
    case "2":
        print("Return a book")
    case _:
        print("Unknown choice")
```

**Sample run**

```text
1. Borrow   2. Return
Choice: 2
Return a book
```

The quotes around `"2"` matter. The reply from `input()` is text, even when you type a digit.

## Common mistakes

> [!WARNING]
> Write `case "cricket":` with quotes when matching a word. A bare name such as `case cricket:` captures the value in a variable. It can make later cases unreachable.

## Quick revision

| Python | What it does |
| --- | --- |
| `match choice:` | Select the value to check. |
| `case 2:` | Match the number 2. |
| `case "2":` | Match the text `"2"`. |
| `case _:` | Accept any remaining value. Put this last. |

## Practice questions

> [!TIP]
> Run each menu with a valid choice and an unexpected choice. Then try pressing Enter without typing anything.

Try each question before opening its link. Tick it off in your own copy when you can explain your answer.

### Easy

- [ ] [Create a menu using `match-case`](./easy/Create%20a%20menu%20using%20match-case.py)
- [ ] [Print a day based on a number](./easy/Print%20a%20day%20based%20on%20a%20number.py)
- [ ] [Print a month based on a number](./easy/Print%20a%20month%20based%20on%20a%20number.py)

### Medium

- [ ] [Build a calculator using `match-case`](./medium/Build%20a%20calculator%20using%20match-case.py)
- [ ] [Build a restaurant menu](./medium/Build%20a%20restaurant%20menu.py)
- [ ] [Build a simple ATM menu](./medium/Build%20a%20simple%20ATM%20menu.py)

### Challenge

- [ ] [Build a command-line application using `match-case` for all menu operations](./Challenge/Build%20a%20command-line%20application%20using%20match-case%20for%20all%20menu%20operations.py)

## Theory and viva questions

<details>
<summary>Do you need break after each case?</summary>

No. Python stops after the first matching case.

</details>

<details>
<summary>Is the wildcard case required?</summary>

No. If nothing matches and there is no fallback, Python continues after the match statement.

</details>

<details>
<summary>When is if easier to read?</summary>

For a range such as `marks >= 75`, an `if` condition is usually clearer. A menu with fixed options works well with `match`.

</details>

---

[← Conditional Statements](../04_Conditional%20Statements/) · [Course index](../README.md#topic-index) · [Loops →](../06_Loops/)
