# 11. F-Strings

[← Tuples](../10_Tuples/) · [Course index](../README.md#topic-index) · [Docstrings →](../12_Docstrings/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

An **f-string** is a formatted string literal. Put `f` before the opening quote and enclose an expression in braces. Python evaluates the expression and puts its formatted result into the text.

## What you’ll practise

Combine text with values, display rupees to two decimal places and show a fraction as a percentage.

## How does a replacement field work?

In `f"₹{amount:.2f}"`, the first `f` tells Python to process the braces. The second `f` has a different job. It asks Python to display a number in fixed-point form.

| Part | Meaning |
| --- | --- |
| `amount` | Expression whose value you want to display |
| `:` | Start of the formatting instructions |
| `.2` | Show two digits after the decimal point here |
| `f` after `.2` | Use fixed-point number formatting |

The result is a string. Formatting a number leaves the original number available for calculations.

## Print a house team score

A team earns five points for each correct answer.

```python
team = "Aravali"
correct = 8
print(f"{team} scored {correct * 5} points.")
```

**Output**

```text
Aravali scored 40 points.
```

Python evaluates the multiplication before inserting the result.

## Format a canteen bill

A glass of nimbu pani costs ₹12.50 in this example.

```python
price = 12.5
print(f"One glass: ₹{price:.2f}")
print(f"Three glasses: ₹{3 * price:.2f}")
print(price)
```

**Output**

```text
One glass: ₹12.50
Three glasses: ₹37.50
12.5
```

The final line shows the original value. Only the displayed price gained a trailing zero.

## Display a test percentage

A student scored 17 out of 20. Work out the fraction before formatting it.

```python
fraction = 17 / 20
print(f"Score: {fraction:.1%}")
```

**Output**

```text
Score: 85.0%
```

The percent format multiplies the fraction by 100 and appends the percent sign.

## Common mistakes

> [!WARNING]
> Multiplying by 100 yourself and then using `%` in the format would display 8500.0% here. Start with the fraction.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `{name}` | Insert the value of name inside an f-string. |
| `{n:03d}` | Pad an integer to at least three characters with zeros. |
| `{{` and `}}` | Display literal braces. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

- [ ] [Print name and age using an f-string](./Practice/Print%20name%20and%20age%20using%20an%20f-string.py)
- [ ] [Display a price using an f-string](./Practice/Display%20a%20price%20using%20an%20f-string.py)
- [ ] [Display a float with exactly 2 decimal places](./Practice/Display%20a%20float%20with%20exactly%202%20decimal%20places.py)
- [ ] [Create a formatted student report](./Practice/Create%20a%20formatted%20student%20report.py)
- [ ] [Create a formatted bill](./Practice/Create%20a%20formatted%20bill.py)
- [ ] [Create a formatted employee profile](./Practice/Create%20a%20formatted%20employee%20profile.py)
- [ ] [Display percentages using f-strings](./Practice/Display%20percentages%20using%20f-strings.py)
- [ ] [Create a formatted receipt](./Practice/Create%20a%20formatted%20receipt.py)

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Why does print("{name}") show the braces?</summary>

Without the leading `f`, Python treats the braces as ordinary text.

</details>

<details>
<summary>Can an f-string contain a calculation?</summary>

Yes. If `n = 4`, then `f"{n * n}"` gives the string `"16"`.

</details>

<details>
<summary>Does formatting a number change its type?</summary>

The formatted result is a string. The variable holding the original number keeps its type.

</details>

---

[← Tuples](../10_Tuples/) · [Course index](../README.md#topic-index) · [Docstrings →](../12_Docstrings/)
