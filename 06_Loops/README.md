# 06. Loops

[← Match-Case Statements](../05_Match-Case%20Statements/) · [Course index](../README.md#topic-index) · [Break and Continue →](../07_Break%20and%20Continue/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **loop** repeats a block of code. One trip through the block is called an **iteration**. The indented lines form the **loop body**.

## What you’ll practise

Choose between `for` and `while`, predict how many times a loop runs and keep a running total.

## How does a loop know when to stop?

A `for` loop takes one item at a time from something you can go through, such as a string or a range of numbers. Python calls such an object an **iterable**. The loop ends when there are no more items.

A `while` loop checks a condition before each iteration. If the condition starts out false, the body runs zero times. If it stays true forever, the loop keeps running unless something stops it.

| Question | `for` | `while` |
| --- | --- | --- |
| What controls repetition? | The next available item | A condition |
| What changes each time? | Python assigns the next item to the loop variable. | Your code usually changes a value used in the condition. |
| When is it useful? | Print one line for each textbook. | Keep reading until you finish a chapter. |

## Print the first three multiples of 7

The school quiz asks for three multiples. Why does the range end at 4?

```python
for number in range(1, 4):
    print(7 * number)
```

**Output**

```text
7
14
21
```

The start is included and the stop is excluded. The loop variable takes the values 1, 2 and 3. Try changing the stop to 5.

## Finish a reading assignment

You have 12 pages left and read four at a time.

```python
pages = 12
while pages > 0:
    pages -= 4
    print(pages)
```

**Output**

```text
8
4
0
```

The last subtraction gives zero. Python prints it, checks the condition again and leaves the loop.

## Count runs across three balls

An **accumulator** is a variable that stores a result as you build it up. Here it starts at zero.

```python
total = 0
for runs in (2, 4, 1):
    total += runs
print(total)
```

**Output**

```text
7
```

The numbers in parentheses give the runs on each ball. The final print sits outside the loop so it shows only the final score.

| Ball | Before | Added | After |
| --- | ---: | ---: | ---: |
| 1 | 0 | 2 | 2 |
| 2 | 2 | 4 | 6 |
| 3 | 6 | 1 | 7 |

## Common mistakes

> [!WARNING]
> If you put `total = 0` inside the loop, you lose the previous score on every ball. Initialise a running total before the loop.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `range(3)` | Produces 0, 1 and 2 when you iterate. |
| `range(5, 0, -2)` | Counts down through 5, 3 and 1. |
| `total += runs` | Adds the current score to the total. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

### Easy

- [ ] [Print numbers from 1 to 10](./easy/Print%20numbers%20from%201%20to%2010.py)
- [ ] [Print numbers from 10 to 1](./easy/Print%20numbers%20from%2010%20to%201.py)
- [ ] [Print even numbers from 1 to 100](./easy/Print%20even%20numbers%20from%201%20to%20100.py)
- [ ] [Print odd numbers from 1 to 100](./easy/Print%20odd%20numbers%20from%201%20to%20100.py)
- [ ] [Print the multiplication table of a number](./easy/Print%20the%20multiplication%20table%20of%20a%20number.py)
- [ ] [Calculate the sum from 1 to 100](./easy/Calculate%20the%20sum%20from%201%20to%20100.py)
- [ ] [Calculate factorial using a loop](./easy/Calculate%20factorial%20using%20a%20loop.py)

### Medium

- [ ] [Count the number of digits in an integer](./medium/Count%20the%20number%20of%20digits%20in%20an%20integer.py)
- [ ] Reverse an integer *(Independent practice)*
- [ ] [Find the sum of digits](./medium/Find%20the%20sum%20of%20digits.py)
- [ ] [Find the product of digits](./medium/Find%20the%20product%20of%20digits.py)
- [ ] [Check whether a number is prime](./medium/Check%20whether%20a%20number%20is%20prime.py)
- [ ] Print all prime numbers between 1 and 100 *(Independent practice)*
- [ ] [Generate Fibonacci numbers](./medium/Generate%20Fibonacci%20numbers.py)
- [ ] Print a star triangle *(Independent practice)*
- [ ] Print a pyramid pattern *(Independent practice)*
- [ ] Print multiplication tables from 1 to 10 *(Independent practice)*

### Challenge

- [ ] [Create a number guessing game](./Challenge/Create%20a%20number%20guessing%20game.py)
- [ ] Find Armstrong numbers in a range *(Independent practice)*
- [ ] [Find perfect numbers in a range](./Challenge/Find%20perfect%20numbers%20in%20a%20range.py)

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>What is a nested loop?</summary>

A loop inside another loop. If the outer loop runs three times and the inner loop completes four iterations each time, its body runs 12 times.

</details>

<details>
<summary>Can a for loop run without range()?</summary>

Yes. In `for letter in "Go":`, the loop visits `"G"` and then `"o"`.

</details>

<details>
<summary>What would happen if you removed the subtraction from the reading example?</summary>

The condition would stay true because `pages` would remain 12. The loop would keep printing 12.

</details>

---

[← Match-Case Statements](../05_Match-Case%20Statements/) · [Course index](../README.md#topic-index) · [Break and Continue →](../07_Break%20and%20Continue/)
