# 15. Sets

[← Recursion](../14_Recursion/) · [Course index](../README.md#topic-index) · [Dictionaries →](../16_Dictionaries/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **set** (`set`) is an unordered collection of distinct items. Each value appears only once. Write a non-empty set with curly braces, as in `{11, 12, 15}`.

## What you’ll practise

Count students without counting anyone twice, check membership and compare two groups.

## Syntax

```python
players = {11, 12, 15}
```

## Count sports day registrations

One student submitted the form twice. Each student has a unique roll number in this class.

```python
entries = [11, 12, 11, 15]
players = set(entries)
print(len(entries))
print(len(players))
print(12 in players)
```

**Output**

```text
4
3
True
```

There are four forms and three students. Keep the original list if you also need the order in which the forms arrived.

## Compare two teams

Who plays both games? Who plays only kabaddi? We use `sorted()` to display roll numbers in a predictable order.

```python
kabaddi = {11, 12, 15}
kho_kho = {12, 15, 18}
print(sorted(kabaddi & kho_kho))
print(sorted(kabaddi - kho_kho))
print(sorted(kabaddi | kho_kho))
```

**Output**

```text
[12, 15]
[11]
[11, 12, 15, 18]
```

The first line shows the **intersection** (both teams). The second shows the **difference** (kabaddi only). The third shows the **union** (either team or both). The square brackets appear because `sorted()` returns a list.

## Update the attendance register

A teacher marks roll number 11 twice. A second call to `add()` leaves the set unchanged.

```python
present = set()
present.add(11)
present.add(11)
present.discard(19)
print(len(present))
```

**Output**

```text
1
```

`discard(19)` does nothing when 19 is missing. Use it when you don’t mind whether the number was there.

## Common mistakes

> [!WARNING]
> `{}` creates an empty dictionary. Use `set()` for an empty set. A set has no first position, so `players[0]` raises `TypeError`. Use `11 in players` to check for a particular student.

## Quick revision

| Python | What it does |
| --- | --- |
| `a.add(x)` | Include x. |
| `a.remove(x)` | Remove x or raise KeyError if absent. |
| `a.discard(x)` | Remove x if present. |
| `a & b` | Keep items in both sets. |
| `a - b` | Keep items in a that are absent from b. |
| `a ^ b` | Keep items in exactly one set. |
| `a <= b` | Check whether every item in a also belongs to b. |

## Practice questions

> [!TIP]
> Draw two overlapping circles. Put students who play both games in the middle.

Try each question before opening the linked file. Tick it off in your own copy once you can explain your answer.

### Easy

- [ ] [Create a set](./easy/Create%20a%20set.py)
- [ ] [Add elements](./easy/Add%20elements.py)
- [ ] [Remove elements](./easy/Remove%20elements.py)
- [ ] [Check whether an element exists](./easy/Check%20whether%20an%20element%20exists.py)
- [ ] [Find set length](./easy/Find%20set%20length.py)

### Medium

- [ ] [Find union](./medium/Find%20union.py)
- [ ] [Find intersection](./medium/Find%20intersection.py)
- [ ] [Find difference](./medium/Find%20difference.py)
- [ ] [Find symmetric difference](./medium/Find%20symmetric%20difference.py)
- [ ] [Check subset](./medium/Check%20subset.py)
- [ ] [Remove duplicates using a set](./medium/Remove%20duplicates%20using%20a%20set.py)
- [ ] [Find common elements between lists](./medium/Find%20common%20elements%20between%20lists.py)

### Challenge

- [ ] [Find all unique words in a sentence](./Challenge/Find%20all%20unique%20words%20in%20a%20sentence.py)
- [ ] [Find characters that occur in one string but not another](./Challenge/Find%20characters%20that%20occur%20in%20one%20string%20but%20not%20another.py)

## Theory and viva questions

Try answering aloud, then expand each question to check your reasoning.

<details>
<summary>What is the difference between union and symmetric difference?</summary>

Union includes everyone on either team. Symmetric difference excludes people on both teams. In this example, only 11 and 18 remain.

</details>

<details>
<summary>Will converting a list to a set preserve the order?</summary>

A set does not guarantee insertion order. Keep a list if the order matters.

</details>

<details>
<summary>Can a list be a set member?</summary>

No. Set members must be hashable. A list is mutable and unhashable. A tuple of integers can be a member.

</details>

---

[← Recursion](../14_Recursion/) · [Course index](../README.md#topic-index) · [Dictionaries →](../16_Dictionaries/)
