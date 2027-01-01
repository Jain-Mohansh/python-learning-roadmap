# 29. map()

[← Lambda Functions](../28_Lambda%20Functions/) · [Course index](../README.md#topic-index) · [filter() →](../30_filter%28%29/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**`map()`** is a built-in Python function that applies a function to each item in a sequence or another iterable. It returns an **iterator**, which gives you results one at a time as you ask for them.

## What you’ll practise

Convert marks from text to numbers, square a list of numbers and calculate a stationery bill using two lists.

## Convert marks to integers

A student enters three marks as text. Before you can add them with `sum()`, you need numbers.

```python
marks = ["72", "85", "90"]
scores = list(map(int, marks))

print(scores)
print("Total:", sum(scores))
```

**Output**

```text
[72, 85, 90]
Total: 247
```

In `map(int, marks)`, Python uses `int` as the conversion rule. When `list()` asks for the results, Python converts `"72"` to `72`, then `"85"` to `85` and finally `"90"` to `90`. The original list still contains strings.

## Use your own function

```python
def square(n):
    return n * n


numbers = [-3, 0, 4]
print(list(map(square, numbers)))
```

**Output**

```text
[9, 0, 16]
```

Pass `square` without parentheses. Python calls it with each number as the results are requested. Writing `square()` here would call it immediately without a number.

## Why is the second list empty?

```python
values = map(int, ["10", "20", "30"])

print(next(values))
print(list(values))
print(list(values))
```

**Output**

```text
10
[20, 30]
[]
```

The first call takes 10. The first list collects the remaining two numbers. By the last line, the iterator has nothing left. If you need the results twice, save them in a list as we did with the marks.

## Calculate a notebook bill

A shop sells three types of notebooks. Multiply each price by the matching quantity.

```python
prices = [25, 40, 15]
quantities = [2, 1, 3]

costs = map(lambda price, count: price * count, prices, quantities)
print(list(costs))
```

**Output**

```text
[50, 40, 45]
```

| Price | Quantity | Cost |
| ---: | ---: | ---: |
| ₹25 | 2 | ₹50 |
| ₹40 | 1 | ₹40 |
| ₹15 | 3 | ₹45 |

**Try it yourself.** Change `quantities` to `[2, 1]`. What happens to the ₹15 notebook?

<details>
<summary>Check your answer</summary>

The output is `[50, 40]`. By default, `map()` stops when the shortest input runs out. For a real bill, check that both lists have the same length first.

</details>

## Run the examples

Open a terminal in [Practice](./Practice/). Run `py convert_marks.py` on Windows or `python3 convert_marks.py` on macOS or Linux.

## Common mistakes

- Printing a map object directly shows a description of the iterator. Use `list()` or a loop to see the values.
- If a mark is `"absent"`, converting it with `int` raises `ValueError` when you reach that item.

## Quick revision

| Expression | What it does |
| --- | --- |
| `map(int, marks)` | Converts each numeric string to an integer. |
| `map(str.upper, cities)` | Produces uppercase city names. |
| `map(lambda n: n + 10, numbers)` | Adds 10 to each number. |

## Practice questions

> [!TIP]
> Predict each result before opening the solution. Try the temperature exercise with −40°C.

- [ ] [Square every number using `map()`](./Practice/squares.py)
- [ ] [Convert strings to uppercase using `map()`](./Practice/uppercase.py)
- [ ] [Convert numeric strings to integers](./Practice/convert_marks.py)
- [ ] [Add 10 to every number](./Practice/add_ten.py)
- [ ] [Convert Celsius to Fahrenheit using `map()`](./Practice/temperature.py)
- [ ] [Combine `map()` with lambda](./Practice/notebook_costs.py)

## Theory and viva questions

<details>
<summary>Do we always need a lambda?</summary>

No. You can pass a built-in function like `int` or your own function like `square`.

</details>

<details>
<summary>Can we calculate the total without creating a list?</summary>

Yes. Use `sum(map(int, marks))` if you only need the total.

</details>

<details>
<summary>How does map() differ from filter()?</summary>

With one list, `map()` produces a result for each item. `filter()` keeps the original items that pass a test.

</details>

---

[← Lambda Functions](../28_Lambda%20Functions/) · [Course index](../README.md#topic-index) · [filter() →](../30_filter%28%29/)
