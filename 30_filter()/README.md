# 30. filter()

[← map()](../29_map%28%29/) · [Course index](../README.md#topic-index)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**`filter()`** is a built-in Python function that keeps items that pass a test. It returns an **iterator**, so Python checks the items as you ask for results.

## What you’ll practise

Pick even numbers, find names starting with a letter and decide which marks meet a pass mark.

## Keep the even numbers

```python
def is_even(n):
    return n % 2 == 0


numbers = [-4, -1, 0, 3, 6]
even = filter(is_even, numbers)
print(list(even))
```

**Output**

```text
[-4, 0, 6]
```

In `filter(is_even, numbers)`, the first argument is the function that checks one number. The second is the list to check. Calling `list(even)` collects the numbers that pass.

| Number | Remainder after dividing by 2 | Keep it? |
| ---: | ---: | --- |
| -4 | 0 | Yes |
| -1 | 1 | No |
| 0 | 0 | Yes |
| 3 | 1 | No |
| 6 | 0 | Yes |

Zero is even because dividing it by two leaves no remainder. Would it also pass the test `n > 0`?

## Which marks qualify?

Suppose the pass mark for a class test is 40. Predict what happens to a student who scores exactly 40.

```python
marks = [39, 40, 72, 18]
passed = filter(lambda mark: mark >= 40, marks)
print(list(passed))
```

**Output**

```text
[40, 72]
```

The equals sign in `>=` includes 40. Change the test to `mark > 40` and only 72 remains.

## Compare map() and filter()

Use the same test with both functions.

```python
marks = [39, 40, 72, 18]

print(list(map(lambda mark: mark >= 40, marks)))
print(list(filter(lambda mark: mark >= 40, marks)))
```

**Output**

```text
[False, True, True, False]
[40, 72]
```

Use `map()` when you want a result for every mark. Use `filter()` when you want the original marks that passed.

## Search a class register

```python
names = ["Asha", "Dev", "aman", "Riya"]
letter = "A"

matches = filter(lambda name: name.lower().startswith(letter.lower()), names)
print(list(matches))
```

**Output**

```text
['Asha', 'aman']
```

The test compares lowercase text. The output keeps the original spelling of each name.

**Try it yourself.** Change the letter to `"z"`. What will Python print?

<details>
<summary>Check your answer</summary>

You get `[]` because no name in this list starts with Z.

</details>

## Run the examples

Open a terminal in [Practice](./Practice/). Run `py even_numbers.py` on Windows or `python3 even_numbers.py` on macOS or Linux.

## Common mistakes

- Pass `is_even` as the test. Writing `is_even()` calls the function without a number.
- After `list(even)` collects all the results, another `list(even)` gives an empty list. Save the first list if you need to reuse it.
- Check the boundary. A five-letter word like Ajmer fails the test `len(city) > 5`.

## Quick revision

| Test | Items kept |
| --- | --- |
| `n % 2 != 0` | Odd integers |
| `n > 50` | Numbers strictly above 50 |
| `n > 0` | Positive numbers |
| `name.startswith("A")` | Names starting with uppercase A |

## Practice questions

> [!TIP]
> Try an empty list, a list with repeated values and a list where nothing matches.

- [ ] [Filter even numbers](./Practice/even_numbers.py)
- [ ] [Filter odd numbers](./Practice/odd_numbers.py)
- [ ] [Filter numbers greater than 50](./Practice/above_fifty.py)
- [ ] [Filter positive numbers](./Practice/positive_numbers.py)
- [ ] [Filter strings longer than 5 characters](./Practice/long_strings.py)
- [ ] [Filter names beginning with a particular letter](./Practice/names_by_letter.py)
- [ ] [Combine `filter()` with lambda](./Practice/passing_marks.py)

## Theory and viva questions

<details>
<summary>Does filter() remove repeated values?</summary>

No. Both copies of 51 survive in [the above-50 example](./Practice/above_fifty.py). Matching items keep their original order.

</details>

<details>
<summary>Does filter() change the original list?</summary>

The filtering operation leaves the list alone. Print `numbers` after collecting the even numbers to check.

</details>

<details>
<summary>What does filter(None, items) do?</summary>

It keeps items that Python treats as true. For example, `list(filter(None, [0, -2, 3]))` gives `[-2, 3]`. To keep only positive numbers, test `n > 0` instead.

</details>

---

[← map()](../29_map%28%29/) · [Course index](../README.md#topic-index)
