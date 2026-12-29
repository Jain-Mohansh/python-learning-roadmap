# 28. Lambda Functions

[← File I/O](../27_File%20IO/) · [Course index](../README.md#topic-index) · [map() →](../29_map%28%29/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **lambda expression** creates a function without giving it a name. Python returns the value of the single expression after the colon.

## What you’ll practise

Square a number, sort a class list by marks and compare two ways of working with a list of scores.

## Read a lambda

```python
print((lambda n: n * n)(5))
```

**Output**

```text
25
```

Read `lambda n: n * n` as “take a number and multiply it by itself”. The final `(5)` calls the function with 5. If you use the calculation in several places, give it a name with `def`.

```python
def square(n):
    return n * n

print(square(5))
```

Both versions print 25. A lambda is particularly useful when another function asks for a short rule.

## Sort a class list

Each tuple contains a name at index 0 and marks at index 1. Who scored the most?

```python
students = [("Riya", 78), ("Dev", 92), ("Asha", 78)]
ranked = sorted(students, key=lambda student: student[1], reverse=True)

print(ranked)
```

**Output**

```text
[('Dev', 92), ('Riya', 78), ('Asha', 78)]
```

The `key` function tells `sorted()` which value to compare. It gives Python 78, 92 and 78. The option `reverse=True` puts the highest mark first. Riya and Asha have equal marks, so they keep their original order.

**Try it yourself.** Change the index to 0 and remove `, reverse=True`. Predict the order before running it.

<details>
<summary>Check your answer</summary>

Asha, Dev, Riya. Python now compares names in ascending order.

</details>

## Change every mark or select a few?

Suppose every student earns two bonus marks.

```python
marks = [38, 40, 75]
updated = map(lambda mark: mark + 2, marks)

print(list(updated))
```

**Output**

```text
[40, 42, 77]
```

Now go back to the original marks. Which scores already meet a pass mark of 40?

```python
marks = [38, 40, 75]
passed = filter(lambda mark: mark >= 40, marks)

print(list(passed))
```

**Output**

```text
[40, 75]
```

The first rule calculates a value for each student. The second tests each mark and keeps the ones that pass. We use `list()` to display the results.

## Run the examples

Open a terminal in [Practice](./Practice/). Run `py sort_tuples.py` on Windows or `python3 sort_tuples.py` on macOS or Linux.

## Common mistakes

- Leave out `return` after the colon. Python returns the expression’s value automatically.
- Use `==` to compare values. A single `=` in place of `==` causes a syntax error here.
- For a rule with several steps, use a named function so each step is easy to follow.

## Quick revision

| Expression | Result when called |
| --- | --- |
| `lambda n: n ** 3` | The cube of n |
| `lambda n: n % 2 == 0` | True for even integers |
| `lambda a, b: a if a >= b else b` | The larger value, or their common value if equal |

## Practice questions

> [!TIP]
> Try the first four tasks with zero, negative numbers and equal inputs where applicable.

- [ ] [Create a lambda that squares a number](./Practice/square.py)
- [ ] [Create a lambda that cubes a number](./Practice/cube.py)
- [ ] [Create a lambda that checks whether a number is even](./Practice/even.py)
- [ ] [Create a lambda that returns the larger of two numbers](./Practice/larger.py)
- [ ] [Sort tuples using lambda](./Practice/sort_tuples.py)
- [ ] [Sort dictionaries using lambda](./Practice/sort_dictionaries.py)
- [ ] [Use lambda with `map()`](./Practice/map_marks.py)
- [ ] [Use lambda with `filter()`](./Practice/filter_marks.py)

## Theory and viva questions

<details>
<summary>Can a lambda take more than one input?</summary>

Yes. Separate parameters with commas before the colon.

</details>

<details>
<summary>Why does the sorting rule return a mark when the output contains complete tuples?</summary>

The mark is only the comparison key. Python puts the original tuples into a new list.

</details>

<details>
<summary>Does sorted() change the original list?</summary>

No. Print `students` after `ranked` to check.

</details>

---

[← File I/O](../27_File%20IO/) · [Course index](../README.md#topic-index) · [map() →](../29_map%28%29/)
