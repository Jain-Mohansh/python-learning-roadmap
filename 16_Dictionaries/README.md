# 16. Dictionaries

[← Sets](../15_Sets/) · [Course index](../README.md#topic-index) · [For Loop with Else →](../17_For%20Loop%20with%20Else/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **dictionary** (`dict`) stores pairs of **keys** and **values**. A key lets you look up its value. In `{101: 84}`, the roll number 101 is the key and the score 84 is its value.

## What you’ll practise

Look up a score, update a record and tell the difference between a missing mark and a zero.

## Syntax

```python
marks = {101: 84, 102: 91}
```

## Find a score by roll number

Two students in a class can have the same name or score. Their roll numbers give you a way to tell their records apart.

```python
marks = {101: 84, 102: 91, 103: 84}
print(marks[102])
print(91 in marks)
print(91 in marks.values())
```

**Output**

```text
91
False
True
```

The middle line checks the keys. The last line checks the scores. That’s why the same number gives two different answers.

## Handle an ungraded paper

A student who scored zero needs a different entry on the report card from someone whose paper hasn’t been marked yet.

```python
marks = {101: 0, 102: 91}
for roll in [101, 102, 103]:
    print(roll, marks.get(roll, "Pending"))
```

**Output**

```text
101 0
102 91
103 Pending
```

`get()` uses the fallback only when the key is missing. Reading `marks[103]` directly would raise `KeyError`.

## Keep a name and a score together

A **nested dictionary** stores another dictionary as a value. Here, both students are called Aman. Only roll number 101 needs a correction.

```python
students = {
    101: {"name": "Aman", "marks": 84},
    102: {"name": "Aman", "marks": 91},
}
students[101]["marks"] = 88
for roll, record in students.items():
    print(roll, record["name"], record["marks"])
```

**Output**

```text
101 Aman 88
102 Aman 91
```

The first pair of brackets selects the student. The second selects the field to change. A phone book uses the same idea when one contact has both a phone number and an email address.

## Common mistakes

> [!WARNING]
> `input()` returns text. If your keys are integers, the text `"101"` won’t find the key `101`. Use one consistent type for roll numbers. If you need to preserve leading zeros, store them as strings.

## Quick revision

| Python | What it does |
| --- | --- |
| `d = {}` | Create an empty dictionary. |
| `d[key] = value` | Add a key or replace its old value. |
| `d.get(key, default)` | Read a value with a fallback. |
| `d.keys()` | View the keys. |
| `d.values()` | View the values, including repeats. |
| `d.items()` | View key-value pairs. |
| `d.pop(key)` | Remove an existing key and return its value. |
| `del d[key]` | Delete an existing entry. |

## Practice questions

> [!TIP]
> Check whether your roll numbers are integers or strings before looking up a score.

Try each question before opening the linked file. Tick it off in your own copy once you can explain your answer.

### Easy

- [ ] [Create a dictionary](./easy/Create%20a%20dictionary.py)
- [ ] [Add a key-value pair](./easy/Add%20a%20key-value%20pair.py)
- [ ] [Update a value](./easy/Update%20a%20value.py)
- [ ] [Delete a key](./easy/Delete%20a%20key.py)
- [ ] [Check whether a key exists](./easy/Check%20whether%20a%20key%20exists.py)
- [ ] [Print all keys](./easy/Print%20all%20keys.py)
- [ ] [Print all values](./easy/Print%20all%20values.py)
- [ ] [Print all key-value pairs](./easy/Print%20all%20key-value%20pairs.py)

### Medium

- [ ] [Create a student database](./medium/Create%20a%20student%20database.py)
- [ ] [Create a phone book](./medium/Create%20a%20phone%20book.py)
- [ ] [Count word frequency](./medium/Count%20word%20frequency.py)
- [ ] [Count character frequency](./medium/Count%20character%20frequency.py)
- [ ] [Find all keys tied for the largest value](./medium/Find%20the%20key%20with%20the%20largest%20value.py)
- [ ] [Merge two dictionaries](./medium/Merge%20two%20dictionaries.py)
- [ ] [Sort a dictionary by values](./medium/Sort%20a%20dictionary%20by%20values.py)
- [ ] [Find duplicate values](./medium/Find%20duplicate%20values.py)

### Challenge

- [ ] [Build a contact manager using dictionaries](./Challenge/Build%20a%20contact%20manager%20using%20dictionaries.py)
- [ ] [Build a student management system](./Challenge/Build%20a%20student%20management%20system.py)
- [ ] [Create nested dictionaries for multiple students](./Challenge/Create%20nested%20dictionaries%20for%20multiple%20students.py)

## Theory and viva questions

Try answering aloud, then expand each question to check your reasoning.

<details>
<summary>Can two keys have the same value?</summary>

Yes. Roll numbers 101 and 103 both scored 84 in the first example. Each key can hold only one value at a time.

</details>

<details>
<summary>Does Python sort dictionary keys automatically?</summary>

A dictionary keeps insertion order. To visit the roll numbers in ascending order, use `for roll in sorted(marks):`.

</details>

<details>
<summary>Can I use a list as a key?</summary>

No. A key must be hashable. For a key that includes both class section and roll number, a tuple such as `("A", 101)` works because both items are hashable.

</details>

---

[← Sets](../15_Sets/) · [Course index](../README.md#topic-index) · [For Loop with Else →](../17_For%20Loop%20with%20Else/)
