# 01. Type Casting

[← Getting Started](../00_Getting%20Started/) · [Course index](../README.md#topic-index) · [User Input →](../02_User%20Input/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**Type casting** means converting a value from one data type to another. For example, `"25"` is text, while `25` is an integer you can use in a calculation.

## What you’ll practise

Choose when to keep text and when to convert it to a number.

## Syntax

```python
price = int("25")
```

## Add two notebook prices

A shop’s price list stores the prices in rupees as text. Predict what each line will print.

```python
first = "25"
second = "15"
print(first + second)
print(int(first) + int(second))
```

**Output**

```text
2515
40
```

The first line joins two pieces of text. The second adds two integers. The notebooks cost ₹40 altogether.

## Count full bottles

You have 3.8 litres of water. How many one-litre bottles can you fill completely?

```python
litres = float("3.8")
print(litres)
print(int(litres))
```

**Output**

```text
3.8
3
```

A `float` can represent a fractional amount. Converting it to an integer drops the fractional part, so you can fill three bottles.

## Keep the zeros on a roll number

Does converting a roll number to an integer and back preserve its spelling?

```python
roll = "007"
print(roll)
print(str(int(roll)))
```

**Output**

```text
007
7
```

The number 7 carries no record of the two zeros. Keep the original text for labels such as roll numbers.

## Common mistakes

> [!WARNING]
> `int("3.8")` raises `ValueError`. Use `float("3.8")` for decimal text. Converting to an integer drops the fractional part even when the number is negative.

## Quick revision

| Python | What it does |
| --- | --- |
| `int("15")` | Convert whole-number text to 15. |
| `float("2.5")` | Read a decimal number. |
| `str(7)` | Return the text `"7"`. |
| `bool(0)` | Return `False`. |
| `type(7)` | Check the type of a value. |

## Practice questions

> [!TIP]
> Try the first seven questions now. Return to the ones involving input and collections after those chapters.

Try each question before opening its link. Tick it off in your own copy when you can explain your answer.

### Easy

- [ ] [Convert `"100"` into an integer](./easy/Convert%20%27100%27%20to%20integer.py)
- [ ] [Convert `"99.5"` into a float](./easy/Convert%20%2799.5%27%20to%20float.py)
- [ ] [Convert `100` into a string](./easy/convert%20100%20to%20a%20string.py)
- [ ] [Convert `True` into an integer](./easy/Convert%20True%20into%20a%20intiger.py)
- [ ] [Convert `0` into a boolean](./easy/convert%200%20into%20bool.py)
- [ ] [Convert a float into an integer](./easy/convert%20float%20to%20integer.py)
- [ ] [Convert an integer into a float](./easy/convert%20int%20to%20float.py)

### Medium

- [ ] [Take age as input and convert it into an integer](./medium/Take%20age%20as%20input%20and%20convert%20it%20into%20an%20integer.py)
- [ ] [Take price as input and convert it into a float](./medium/Take%20price%20as%20input%20and%20convert%20it%20into%20a%20float.py)
- [ ] [Take two numbers as strings and calculate their sum](./medium/Take%20two%20numbers%20as%20strings%20and%20calculate%20their%20sum.py)
- [ ] [Convert a list of numeric strings into a list of integers](./medium/Convert%20a%20list%20of%20numeric%20strings%20into%20a%20list%20of%20integers.py)
- [ ] [Convert a tuple into a list](./medium/Convert%20a%20tuple%20into%20a%20list.py)
- [ ] [Convert a list into a tuple](./medium/Convert%20a%20list%20into%20a%20tuple.py)
- [ ] [Convert a list into a set](./medium/Convert%20a%20list%20into%20a%20set.py)

### Challenge

- [ ] [Take `"10 20 30 40 50"` as input and convert it into `[10, 20, 30, 40, 50]`](./Challenge/Take%20numbers%20as%20input%20and%20convert%20it%20into%20list.py)
- [ ] [Take comma-separated marks and calculate their average](./Challenge/Take%20comma-separated%20marks%20and%20calculate%20their%20average.py)

## Theory and viva questions

<details>
<summary>Does int() round a number?</summary>

It truncates towards zero. For example, `int(-2.9)` gives `-2`.

</details>

<details>
<summary>Why does bool("0") return True?</summary>

The string contains one character. Any non-empty string is truthy, even `"False"`.

</details>

<details>
<summary>Does int(first) change first?</summary>

No. It returns an integer. Assign it to a variable if you want to use it again.

</details>

---

[← Getting Started](../00_Getting%20Started/) · [Course index](../README.md#topic-index) · [User Input →](../02_User%20Input/)
