# 17. For Loop with Else

[← Dictionaries](../16_Dictionaries/) · [Course index](../README.md#topic-index) · [Exception Handling →](../18_Exception%20Handling/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **loop else clause** is a block that runs when a loop finishes normally. For a `for` loop, that means Python ran out of items. A `break` in that loop skips its `else` block.

## What you’ll practise

Trace a search, explain what happens with an empty list and test a number for prime factors.

## Which statement owns the else?

Look at the indentation. An `else` lined up with `if` responds to one condition. An `else` lined up with `for` responds to how the whole loop finished.

Imagine checking the school bus register for roll number 14. After reading the first name, you know whether that **one** student matches. You can say “not found” only after checking the **whole** register.

## Search the bus register

Run the same search three times. The last bus has an empty register.

```python
def check_bus(register, target):
    for roll in register:
        if roll == target:
            print("On the bus")
            break
    else:
        print("Not found")


check_bus([11, 14, 19], 14)
check_bus([11, 19], 14)
check_bus([], 14)
```

**Output**

```text
On the bus
Not found
Not found
```

| Register | Items checked | How the loop ends | Does else run? |
| --- | --- | --- | --- |
| First | 11, 14 | A match triggers `break` | No |
| Second | 11, 19 | No items left | Yes |
| Third | None | Empty from the start | Yes |

## Skip an entry

Roll number 12 is absent. Does skipping that entry prevent the closing message?

```python
for roll in [11, 12, 13]:
    if roll == 12:
        continue
    print(roll)
else:
    print("Register complete")
```

**Output**

```text
11
13
Register complete
```

`continue` skips one iteration. Python still reaches the end of the list.

## Test a whole number for primality

A prime number is an integer greater than 1 with exactly two positive divisors. Stop as soon as you find a divisor between 2 and the number itself, excluding the number.

```python
def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            break
    else:
        return True
    return False


print(is_prime(1), is_prime(2), is_prime(9))
```

**Output**

```text
False True False
```

For 2, the range is empty and the loop’s `else` runs. For 9, the divisor 3 triggers `break`. This simple version is meant for small numbers.

## Common mistakes

> [!WARNING]
> Putting “Not found” inside the loop can report failure before a later item matches. Align `else` with `for` when the message depends on finishing the search.

## Quick revision

| Term | Meaning |
| --- | --- |
| `break` | Leaves the nearest loop and skips its else clause. |
| `continue` | Moves to the next iteration. |
| `return` | Leaves the function, so a pending loop else is skipped. |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off in your own copy when you can explain the result.

- [ ] [Search for an element using `for-else`](./Practice/Search%20for%20an%20element%20using%20for-else.py)
- [ ] [Check whether a number is prime using `for-else`](./Practice/Check%20whether%20a%20number%20is%20prime%20using%20for-else.py)
- [ ] [Search for a username using `for-else`](./Practice/Search%20for%20a%20username%20using%20for-else.py)
- [ ] [Find whether a number exists in a list](./Practice/Find%20whether%20a%20number%20exists%20in%20a%20list.py)
- [ ] [Demonstrate when loop `else` executes](./Practice/Demonstrate%20when%20loop%20else%20executes.py)
- [ ] Explain the difference between `if-else` and loop `else` *(Independent practice)*

## Theory and viva questions

Try answering aloud before opening each explanation.

<details>
<summary>Can the else block run when the loop body never runs?</summary>

Yes. An empty iterable finishes normally.

</details>

<details>
<summary>Does a successful search automatically skip else?</summary>

Only if the code exits the loop early, for example with `break`. A true condition alone does not stop a loop.

</details>

<details>
<summary>Can a while loop have an else clause?</summary>

Yes. It runs when the condition becomes false, including when it is false at the first check.

</details>

---

[← Dictionaries](../16_Dictionaries/) · [Course index](../README.md#topic-index) · [Exception Handling →](../18_Exception%20Handling/)
