# 21. enumerate()

[← Custom Errors](../20_Custom%20Errors/) · [Course index](../README.md#topic-index) · [Virtual Environment →](../22_Virtual%20Environment/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**enumerate()** is a built-in Python function that pairs each item from an iterable with a running count. Counting starts at zero unless you supply a different starting value.

## What you’ll practise

Print a numbered register, distinguish a display number from a list index and find every position tied for the highest score.

## What does enumerate return?

The call `enumerate(names, start=1)` returns an **iterator**. An iterator supplies one item at a time as a loop asks for it. Here, each item is a pair containing a count and a value. Two loop variables unpack that pair.

| Form | What you get on each iteration |
| --- | --- |
| `for name in names:` | Just the name |
| `for i in range(len(names)):` | A list index you can use with `names[i]` |
| `for i, name in enumerate(names):` | A zero-based count and the name together |

## Inspect the pairs

Convert the iterator to a list to see all the pairs in a small example.

```python
names = ["Riya", "Dev", "Riya"]
print(list(enumerate(names)))
```

**Output**

```text
[(0, 'Riya'), (1, 'Dev'), (2, 'Riya')]
```

Even though Riya appears twice, each occurrence has its own position. Asking for `names.index("Riya")` would give only the first matching position.

## Number the entries on a noticeboard

Students expect the first entry to be numbered 1. The underlying list still begins at index 0.

```python
events = ["Quiz", "Kabaddi", "Debate"]
for number, event in enumerate(events, start=1):
    print(f"{number}. {event}")
print("Index zero:", events[0])
```

**Output**

```text
1. Quiz
2. Kabaddi
3. Debate
Index zero: Quiz
```

Changing `start` changes the count printed beside the items. It never skips items or edits the list.

## Find a tie in the class test

The list has at least one score. Find every position that shares the maximum.

```python
marks = [74, 91, 83, 91]
best = max(marks)
for index, score in enumerate(marks):
    if score == best:
        print("Index", index, "scored", score)
```

**Output**

```text
Index 1 scored 91
Index 3 scored 91
```

| Index | Score | Equal to 91? | Action |
| ---: | ---: | --- | --- |
| 0 | 74 | No | Skip |
| 1 | 91 | Yes | Print |
| 2 | 83 | No | Skip |
| 3 | 91 | Yes | Print |

The loop keeps going after the first match. Add a `break` after the print and predict what disappears.

## Common mistakes

> [!WARNING]
> With `start=1`, using `events[number]` for the first event would select the second item. Use the unpacked value directly. Also check for an empty list before calling `max()`.

## Quick revision

| Term | Meaning |
| --- | --- |
| `enumerate(items)` | Start counting at 0. |
| `enumerate(items, start=5)` | Pair the first item with 5. |
| `list(enumerate(items))` | Collect all pairs in a list. |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off in your own copy when you can explain the result.

- [ ] [Print list elements with indexes](./Practice/list%20index.py)
- [ ] [Start enumeration from 1](./Practice/list%20index%201.py)
- [ ] [Enumerate a list of students](./Practice/students%20list.py)
- [ ] [Enumerate marks](./Practice/marks.py)
- [ ] [Find the index of the largest number using `enumerate()`](./Practice/largest.py)
- [ ] [Create a numbered menu using `enumerate()`](./Practice/menu.py)

## Theory and viva questions

Try answering aloud before opening each explanation.

<details>
<summary>Does enumerate work on strings?</summary>

Yes. Each character is paired with its count, including spaces.

</details>

<details>
<summary>Does start=2 skip the first two items?</summary>

No. The first item gets count 2. To skip two list items, iterate over `items[2:]`.

</details>

<details>
<summary>Can I loop over the same enumerate object twice?</summary>

Once the iterator has been exhausted it has no more pairs. Create a fresh one from the original list to start again.

</details>

---

[← Custom Errors](../20_Custom%20Errors/) · [Course index](../README.md#topic-index) · [Virtual Environment →](../22_Virtual%20Environment/)
