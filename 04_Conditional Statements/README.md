# 04. Conditional Statements

[← Strings](../03_Strings/) · [Course index](../README.md#topic-index) · [Match-Case Statements →](../05_Match-Case%20Statements/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **conditional statement** lets Python decide which lines of code to run. A condition is a test such as `seats > 0` that gives either `True` or `False`.

## What you’ll practise

Write a condition, choose between alternatives and test what happens at the exact point where the answer changes.

## Syntax

```python
seats = 2
if seats > 0:
    print("Seat available")
```

## Check a library book

In this example, a book is due on day 7. What happens if you return it on day 8?

```python
day = 8
if day > 7:
    print("Book is overdue")
print("Return recorded")
```

**Output**

```text
Book is overdue
Return recorded
```

Change `day` to 7. The first message disappears. The last line still runs because it sits outside the indented block.

## Make pairs for badminton

Can everyone find a partner? The `%` operator gives the remainder after division.

```python
players = 15
if players % 2 == 0:
    print("Everyone has a partner")
else:
    print("One player needs a partner")
```

**Output**

```text
One player needs a partner
```

Dividing 15 by 2 leaves 1. The test is false, so Python runs the `else` block.

## Read a cricket scoreboard

Compare the two final scores in a class match.

```python
blue = 72
green = 72
if blue > green:
    print("Blue wins")
elif green > blue:
    print("Green wins")
else:
    print("Tie")
```

**Output**

```text
Tie
```

Python checks the conditions from top to bottom. The first true branch runs. Here both tests are false, so the scores must be equal.

## Common mistakes

> [!WARNING]
> Use `=` to assign a value and `==` to compare two values. Put a colon after each condition and after `else`. Indent the lines inside each branch by four spaces.

## Quick revision

| Python | What it does |
| --- | --- |
| `if` | Start a decision. |
| `elif` | Try another condition if earlier tests failed. |
| `else` | Run when no earlier condition passed. |
| `>=` | Greater than or equal to. |
| `and` | Require both conditions to be true. |
| `or` | Require at least one condition to be true. |

## Practice questions

> [!TIP]
> Test a value below the boundary, one exactly on it and one above it. Treat rates and eligibility rules in these exercises as practice assumptions.

Try each question before opening its link. Tick it off in your own copy when you can explain your answer.

### Easy

- [ ] [Check whether a number is positive, negative, or zero](./easy/Check%20whether%20a%20number%20is%20positive%2C%20negative%2C%20or%20zero.py)
- [ ] [Check whether a number is even or odd](./easy/Check%20whether%20a%20number%20is%20even%20or%20odd.py)
- [ ] [Check whether a person is eligible to vote](./easy/Check%20whether%20a%20person%20is%20eligible%20to%20vote.py)
- [ ] [Check whether a number is divisible by 5](./easy/Check%20whether%20a%20number%20is%20divisible%20by%205.py)
- [ ] [Find the larger of two numbers](./easy/Find%20the%20larger%20of%20two%20numbers.py)

### Medium

- [ ] [Find the largest of three numbers](./medium/Find%20the%20largest%20of%20three%20numbers.py)
- [ ] [Create a grade calculator](./medium/Create%20a%20grade%20calculator.py)
- [ ] [Create a login system](./medium/Create%20a%20login%20system.py)
- [ ] [Check whether a year is a leap year](./medium/Check%20whether%20a%20year%20is%20a%20leap%20year.py)
- [ ] [Check whether a character is a vowel or consonant](./medium/Check%20whether%20a%20character%20is%20a%20vowel%20or%20consonant.py)
- [ ] [Calculate an electricity bill using slabs](./medium/Calculate%20an%20electricity%20bill%20using%20slabs.py)
- [ ] [Calculate tax using different income ranges](./medium/Calculate%20tax%20using%20different%20income%20ranges..py)

### Challenge

- [ ] [Create a rock-paper-scissors game](./Challenge/Create%20a%20rock-paper-scissors%20game.py)
- [ ] [Create an age-based ticket pricing system](./Challenge/Create%20an%20age-based%20ticket%20pricing%20system.py)
- [ ] [Create a BMI calculator](./Challenge/Create%20a%20BMI%20calculator..py)

## Theory and viva questions

<details>
<summary>Can you use if without else?</summary>

Yes. In the library example, the overdue message appears only when needed.

</details>

<details>
<summary>How is elif different from a second if?</summary>

Two separate `if` statements can both run. An `if/elif` chain runs at most one branch.

</details>

<details>
<summary>How do you check whether a score is between 0 and 100, including both?</summary>

Use `0 <= score <= 100`.

</details>

---

[← Strings](../03_Strings/) · [Course index](../README.md#topic-index) · [Match-Case Statements →](../05_Match-Case%20Statements/)
