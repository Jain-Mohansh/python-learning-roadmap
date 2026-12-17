# 14. Recursion

[← PEP 8](../13_PEP%208/) · [Course index](../README.md#topic-index) · [Sets →](../15_Sets/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**Recursion** is a technique in which a function calls itself to solve a smaller version of a problem. A **base case** gives an answer directly. A **recursive case** makes another call that moves towards a base case.

## What you’ll practise

Identify the stopping rule, trace calls and returns, and decide when a loop is simpler.

## Why do earlier calls wait?

Each call has its own local values. If a call needs another call’s result, Python keeps track of where to resume. These unfinished calls form the **call stack**. The most recent call finishes first when the base case is reached.

| Feature | Loop | Recursion |
| --- | --- | --- |
| Repetition | Another iteration of a block | Another function call |
| Stopping rule | Condition becomes false, items run out or a break runs | A case returns without calling the function again |
| Memory for a simple countdown | A counter is enough | Each unfinished call needs space |

The examples below assume small, non-negative integers.

## Count down to the start of a race

The number gets smaller on each call. What happens when it reaches zero?

```python
def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)


countdown(3)
```

**Output**

```text
3
2
1
Go!
```

The base case prints the final message and returns. Without that return, the function would keep counting into negative numbers.

## Trace a factorial

Three runners can stand in six different orders. There are three choices for the first position, two for the second and one for the last. This product is called **3 factorial**, written **3!**.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(factorial(3))
```

**Output**

```text
6
```

By definition, 0! is 1. Read the first two columns downwards to follow the calls. Then read the final column upwards to follow the returns.

| Call | Waiting for | Value returned |
| --- | --- | ---: |
| `factorial(3)` | 3 × factorial(2) | 6 |
| `factorial(2)` | 2 × factorial(1) | 2 |
| `factorial(1)` | 1 × factorial(0) | 1 |
| `factorial(0)` | Nothing, base case | 1 |

## Change the printing order

This time the print statement comes after the recursive call. Predict which number appears first.

```python
def count_up(n):
    if n == 0:
        return
    count_up(n - 1)
    print(n)


count_up(3)
```

**Output**

```text
1
2
3
```

The call with 1 resumes first after the base case. It prints 1, then the waiting calls print 2 and 3.

## Common mistakes

> [!WARNING]
> For a negative starting number, subtracting 1 takes you farther from zero. Check the input before calling these functions. Too many nested calls can raise `RecursionError` even if a base case exists.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| Base case | Returns directly. |
| Recursive case | Solves a smaller problem and uses its result. |
| Call stack | Tracks unfinished calls and their local values. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

### Medium

- [ ] [Print N to 1 recursively](./easy/Print%20N%20to%201%20recursively.py)
- [ ] [Print 1 to N recursively](./easy/Print%201%20to%20N%20recursively.py)
- [ ] [Calculate factorial recursively](./easy/Calculate%20factorial%20recursively.py)
- [ ] [Calculate sum from 1 to N recursively](./easy/Calculate%20sum%20from%201%20to%20N%20recursively.py)
- [ ] [Calculate sum of digits recursively](./easy/Calculate%20sum%20of%20digits%20recursively.py)
- [ ] [Reverse a string recursively](./easy/Reverse%20a%20string%20recursively.py)

### Challenge

- [ ] [Generate Fibonacci recursively](./medium/Generate%20Fibonacci%20recursively.py)
- [ ] [Calculate `x^n` recursively](./medium/Calculate%20x%5En%20recursively.py)
- [ ] [Find GCD recursively](./medium/Find%20GCD%20recursively.py)
- [ ] Solve Tower of Hanoi *(Independent practice)*
- [ ] Implement binary search recursively *(Independent practice)*

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Is a base case enough to guarantee that recursion stops?</summary>

No. Each path must also make progress towards a stopping case. Calling `factorial(n)` again with the same positive number would never reach zero.

</details>

<details>
<summary>Why does the factorial function need return before the multiplication?</summary>

The earlier call needs the computed number. Without that return, the function would give its caller `None` for positive inputs.

</details>

<details>
<summary>When would you prefer a loop?</summary>

For a long countdown or a running total, a loop avoids building up many waiting calls.

</details>

---

[← PEP 8](../13_PEP%208/) · [Course index](../README.md#topic-index) · [Sets →](../15_Sets/)
