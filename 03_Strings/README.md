# 03. Strings

[← User Input](../02_User%20Input/) · [Course index](../README.md#topic-index) · [Conditional Statements →](../04_Conditional%20Statements/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **string** (`str`) is a sequence of characters used to store text. A letter, a space and a digit can each be a character. Put the text inside single or double quotes, as in `"Jaipur"`.

## What you’ll practise

Read a character by its position, take part of a string and clean up text without losing the original.

## Syntax

```python
city = "Jaipur"
```

## Why keep a roll number as text?

A school prints roll numbers with three digits. What happens to the first two zeros if you turn the roll number into an integer?

```python
roll = "007"
print(roll)
print(int(roll))
print(len(roll))
```

**Output**

```text
007
7
3
```

Keep the roll number as text when the zeros matter. Use an integer for something you need to calculate, like the number of students present.

## Read a bus route

Python counts positions, called **indices**, from zero. A **slice** takes a range of characters. It starts at the first index and stops just before the second.

```python
route = "JAI-42"
print(route[0])
print(route[:3])
print(route[-2:])
```

**Output**

```text
J
JAI
42
```

In `route[:3]`, Python takes positions 0, 1 and 2. A negative index counts from the end, so `-1` points to the last character.

## Clean up a name on a form

Someone typed a name with extra spaces. A string is **immutable**, which means you cannot edit its characters in place. Save the result of each change.

```python
name = "  Meera Rao  "
clean = name.strip()
print(clean)
print(clean.upper())
print(clean)
```

**Output**

```text
Meera Rao
MEERA RAO
Meera Rao
```

`strip()` leaves the space between the two names alone. The last line still prints `Meera Rao` because `upper()` returned a separate result.

## Common mistakes

> [!WARNING]
> `name[0] = "N"` raises `TypeError`. To change the first letter of a non-empty name, build a new string with `"N" + name[1:]`. Keep the original spelling when you only need to compare two names.

## Quick revision

| Python | What it does |
| --- | --- |
| `len(s)` | Count characters, including spaces. |
| `s.lower()`, `s.upper()` | Return lowercase or uppercase text. |
| `s.strip()` | Remove whitespace from both ends. |
| `s.split()` | Split text into words at whitespace. |
| `s.replace("bus", "van")` | Replace occurrences of one piece of text. |
| `s.count("a")` | Count occurrences of lowercase a. |

## Practice questions

> [!TIP]
> Count spaces when you work out a character’s position.

Try each question before opening the linked file. Tick it off in your own copy once you can explain your answer.

### Easy

- [ ] [Find the length of a string](./easy/Find%20the%20length%20of%20a%20string.py)
- [ ] [Convert a string to uppercase](./easy/Convert%20a%20string%20to%20uppercase.py)
- [ ] [Convert a string to lowercase](./easy/Convert%20a%20string%20to%20lowercase.py)
- [ ] [Reverse a string](./easy/Reverse%20a%20string.py)
- [ ] [Check whether a string starts with a particular character](./easy/Check%20whether%20a%20string%20starts%20with%20a%20particular%20character.py)
- [ ] [Check whether a string ends with a particular character](./easy/Check%20whether%20a%20string%20ends%20with%20a%20particular%20character.py)
- [ ] [Count occurrences of a character](./easy/Count%20occurrences%20of%20a%20character.py)
- [ ] [Replace one word with another](./easy/Replace%20one%20word%20with%20another.py)
- [ ] [Remove spaces from a string](./easy/Remove%20spaces%20from%20a%20string.py)

### Medium

- [ ] [Count the number of words in a sentence](./medium/Count%20the%20number%20of%20words%20in%20a%20sentence.py)
- [ ] [Count vowels in a string](./medium/Count%20vowels%20in%20a%20string.py)
- [ ] [Count consonants in a string](./medium/Count%20consonants%20in%20a%20string.py)
- [ ] [Check whether a string is a palindrome](./medium/Check%20whether%20a%20string%20is%20a%20palindrome.py)
- [ ] [Find the longest word in a sentence](./medium/Find%20the%20longest%20word%20in%20a%20sentence.py)
- [ ] [Find the shortest word in a sentence](./medium/Find%20the%20shortest%20word%20in%20a%20sentence.py)
- [ ] [Reverse every word in a sentence](./medium/Reverse%20every%20word%20in%20a%20sentence.py)
- [ ] [Remove duplicate characters](./medium/Remove%20duplicate%20characters.py)

### Challenge

- [ ] [Check whether two strings are anagrams](./Challenge/Check%20whether%20two%20strings%20are%20anagrams.py)
- [ ] [Find the most frequent character](./Challenge/Find%20the%20most%20frequent%20character.py)
- [ ] [Find the first non-repeating character](./Challenge/Find%20the%20first%20non-repeating%20character.py)
- [ ] [Reverse a string without using `[::-1]`](./Challenge/Reverse%20a%20string%20without%20using%20sclicing.py)

## Theory and viva questions

Try answering aloud, then expand each question to check your reasoning.

<details>
<summary>Is `"12" + "3"` equal to 15?</summary>

No. The result is `"123"`. The `+` operator joins strings. Convert both to integers to add them as numbers.

</details>

<details>
<summary>What does `"Jaipur"[1:4]` return?</summary>

`"aip"`. The slice includes positions 1, 2 and 3.

</details>

<details>
<summary>How can you check whether a word reads the same backwards?</summary>

Compare the word with `word[::-1]`. For example, `"madam"` reads the same both ways.

</details>

---

[← User Input](../02_User%20Input/) · [Course index](../README.md#topic-index) · [Conditional Statements →](../04_Conditional%20Statements/)
