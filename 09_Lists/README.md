# 09. Lists

[← Functions](../08_Functions/) · [Course index](../README.md#topic-index) · [Tuples →](../10_Tuples/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **list** (`list`) stores items in order. You can change, add or remove items, and the same value can appear more than once. Write the items inside square brackets, as in `[4, 1, 4]`.

## What you’ll practise

Read a score by position, correct an entry and sort a copy while keeping the original order.

## Syntax

```python
runs = [1, 4, 0, 2, 4, 6]
```

## Follow a cricket over

Suppose you wrote down the runs scored on each of six legal deliveries. Both fours matter, and the order tells you which ball went for six.

```python
runs = [1, 4, 0, 2, 4, 6]
print(runs[0])
print(runs[-1])
print(sum(runs))
```

**Output**

```text
1
6
17
```

The first item has index `0`. The last item has index `-1`. What would you write to read the third ball?

## Correct the score

The scorer wrote down zero for the third ball. The batter actually scored one run. Lists are **mutable**, so you can correct just that entry.

```python
runs = [1, 4, 0, 2, 4, 6]
runs[2] = 1
print(runs)
print(sum(runs))
```

**Output**

```text
[1, 4, 1, 2, 4, 6]
18
```

The total went up by one. You can use the same idea to correct a mark in a list of test scores.

## Keep a batting order

A player joins the queue, then the first player walks out to bat. The coach also wants a list of the remaining players in alphabetical order.

```python
queue = ["Asha", "Zoya"]
queue.append("Diya")
print(queue.pop(0))
print(sorted(queue))
print(queue)
```

**Output**

```text
Asha
['Diya', 'Zoya']
['Zoya', 'Diya']
```

`pop(0)` removes and returns the first player. `sorted(queue)` creates a new list, so Zoya still bats next.

## Common mistakes

> [!WARNING]
> Avoid `queue = queue.sort()`. The method changes the list in place and returns `None`. Use `queue.sort()` on its own if you want to change the order, or `ordered = sorted(queue)` to keep both versions.

## Quick revision

| Python | What it does |
| --- | --- |
| `a.append(x)` | Add one item at the end. |
| `a.extend(b)` | Add each item from another collection. |
| `a.insert(i, x)` | Insert an item at position i. |
| `a.remove(x)` | Remove the first matching value. |
| `a.pop()` | Remove and return the last item. |
| `a[:3]` | Copy up to the first three items. |

## Practice questions

> [!TIP]
> Draw six boxes and label them 0 to 5 before you change a score.

Try each question before opening the linked file. Tick it off in your own copy once you can explain your answer.

### Easy

- [ ] [Create a list of 10 numbers](./easy/Create%20a%20list%20of%2010%20numbers.py)
- [ ] [Add an element using `append()`](./easy/Add%20an%20element%20using%20append.py)
- [ ] [Insert an element using `insert()`](./easy/Insert%20an%20element%20using%20insert.py)
- [ ] [Remove an element](./easy/Remove%20an%20element.py)
- [ ] [Pop an element](./easy/Pop%20an%20element.py)
- [ ] [Find the length](./easy/Find%20the%20length.py)
- [ ] [Find the largest value](./easy/Find%20the%20largest%20value.py)
- [ ] [Find the smallest value](./easy/Find%20the%20smallest%20value.py)
- [ ] [Sort a list](./easy/Sort%20a%20list.py)
- [ ] [Reverse a list](./easy/Reverse%20a%20list.py)

### Medium

- [ ] [Remove duplicates](./medium/Remove%20duplicates.py)
- [ ] [Find the second-largest number](./medium/Find%20the%20second-largest%20number.py)
- [ ] [Find the second-smallest number](./medium/Find%20the%20second-smallest%20number.py)
- [ ] [Count occurrences of an element](./medium/Count%20occurrences%20of%20an%20element.py)
- [ ] [Find common elements between two lists](./medium/Find%20common%20elements%20between%20two%20lists.py)
- [ ] [Merge two lists](./medium/Merge%20two%20lists.py)
- [ ] [Separate even and odd numbers](./medium/Separate%20even%20and%20odd%20numbers.py)
- [ ] [Find numbers greater than 50](./medium/Find%20numbers%20greater%20than%2050.py)
- [ ] [Rotate a list](./medium/Rotate%20a%20list.py)
- [ ] [Flatten a nested list](./medium/Flatten%20a%20nested%20list.py)

### Challenge

- [ ] [Find the missing number from 1 to N](./Challenge/Find%20the%20missing%20number%20from%201%20to%20N.py)
- [ ] [Find duplicate elements](./Challenge/Find%20duplicate%20elements.py)
- [ ] [Find intersection of three lists](./Challenge/Find%20intersection%20of%20three%20lists.py)
- [ ] Sort a list without using `sort()` or `sorted()`. *(Independent practice)*

## Theory and viva questions

Try answering aloud, then expand each question to check your reasoning.

<details>
<summary>How do you start an empty list?</summary>

Use `items = []`. Then call `items.append(value)` to add a value.

</details>

<details>
<summary>What happens if you read index 6 of a six-item list?</summary>

Python raises `IndexError`. The six non-negative indices run from 0 to 5.

</details>

<details>
<summary>Does `backup = runs` copy the scores?</summary>

Both names point to the same list. For a list of numbers, use `backup = runs.copy()` to keep a separate copy.

</details>

---

[← Functions](../08_Functions/) · [Course index](../README.md#topic-index) · [Tuples →](../10_Tuples/)
