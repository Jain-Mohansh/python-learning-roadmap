# 10. Tuples

[← Lists](../09_Lists/) · [Course index](../README.md#topic-index) · [F-Strings →](../11_F-Strings/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **tuple** (`tuple`) is an ordered collection of items whose positions cannot be reassigned after creation. A tuple can contain repeated values. You’ll often see it written with parentheses, as in `("B", 12)`.

## What you’ll practise

Read values by position, unpack a pair into named variables and recognise a one-item tuple.

## Syntax

```python
seat = (12, 4)
```

## Read a seat assignment

An exam slip gives a room number and a seat number. Their order matters. Room 12, seat 4 means something different from room 4, seat 12.

```python
seat = (12, 4)
print(seat[0])
print(seat[1])
```

**Output**

```text
12
4
```

Use a tuple when the values belong together and their positions have a fixed meaning.

## Give each value a name

**Unpacking** means assigning the items to separate variables in one step.

```python
seat = (12, 4)
room, desk = seat
print("Room", room)
print("Desk", desk)
```

**Output**

```text
Room 12
Desk 4
```

The first value goes to `room`, the second to `desk`. Choose names that explain what the numbers mean.

## Return two results from a function

A teacher wants the lowest and highest marks from a non-empty list. Python can return the pair as one tuple.

```python
def score_range(marks):
    return min(marks), max(marks)

result = score_range([68, 92, 75])
print(result)
low, high = result
print(high - low)
```

**Output**

```text
(68, 92)
24
```

The comma in the return statement packs the two values into a tuple. The last line calculates the gap between the scores.

## Common mistakes

> [!WARNING]
> `(12)` is just the number 12. Write `(12,)` for a one-item tuple. Trying to change `seat[1]` directly raises `TypeError`. If the desk changes, make a new pair with `seat = (seat[0], 5)`.

## Quick revision

| Python | What it does |
| --- | --- |
| `()` | Create an empty tuple. |
| `(7,)` | Create a tuple with one number. |
| `t[1:3]` | Take the items at indices 1 and 2 if present. |
| `t.count(x)` | Count matching items. |
| `t.index(x)` | Find the first matching index. |
| `list(t)` | Make a list from the tuple. |

## Practice questions

> [!TIP]
> Read the values from left to right and match each one to a variable name.

Try each question before opening the linked file. Tick it off in your own copy once you can explain your answer.

- [ ] [Create a tuple containing 5 numbers](./Practice/Create%20a%20tuple%20containing%205%20numbers.py)
- [ ] [Access an element from a tuple](./Practice/Access%20an%20element%20from%20a%20tuple.py)
- [ ] [Slice a tuple](./Practice/Slice%20a%20tuple.py)
- [ ] [Count an element](./Practice/Count%20an%20element.py)
- [ ] [Find the index of an element](./Practice/Find%20the%20index%20of%20an%20element.py)
- [ ] [Unpack a tuple](./Practice/Unpack%20a%20tuple.py)
- [ ] [Swap two variables using tuple unpacking](./Practice/Swap%20two%20variables%20using%20tuple%20unpacking.py)
- [ ] [Convert tuple to list](./Practice/Convert%20tuple%20to%20list.py)
- [ ] [Convert list to tuple](./Practice/Convert%20list%20to%20tuple.py)
- [ ] [Create and access a nested tuple](./Practice/Create%20and%20access%20a%20nested%20tuple.py)
- [ ] [Create a function that returns multiple values using a tuple](./Practice/Create%20a%20function%20that%20returns%20multiple%20values%20using%20a%20tuple.py)

## Theory and viva questions

Try answering aloud, then expand each question to check your reasoning.

<details>
<summary>When would you choose a list instead?</summary>

Use a list for a queue where students join or leave. A tuple suits a fixed pair such as room and desk.

</details>

<details>
<summary>What happens if you unpack three values into two names?</summary>

Python raises `ValueError` for ordinary unpacking. Use three names, or collect extra items with a starred name such as `first, *rest = (1, 2, 3)`.

</details>

<details>
<summary>Can a tuple contain a list?</summary>

Yes. You can change the contents of that inner list, even though you cannot replace the tuple item itself.

</details>

---

[← Lists](../09_Lists/) · [Course index](../README.md#topic-index) · [F-Strings →](../11_F-Strings/)
