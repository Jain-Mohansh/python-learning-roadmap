# 08. Functions

[← Break and Continue](../07_Break%20and%20Continue/) · [Course index](../README.md#topic-index) · [Lists →](../09_Lists/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **function** is a named block of code that performs a task when you call it. It can receive values, called **arguments**, and send a result back with `return`.

## What you’ll practise

Define and call a function, explain the difference between parameters and arguments, and reuse a result in another calculation.

## What happens during a function call?

When Python reaches a `def` statement, it creates the function. The indented body runs when you call it. Each call has its own local names, so two calls can use different values for the same parameter.

1. Python evaluates the arguments in the call.
2. It assigns the resulting values to the function’s parameters.
3. It runs the body until a `return` statement or the end of the function.
4. The caller receives the result. Reaching the end without an explicit return value gives `None`.

| Term | Example | Meaning |
| --- | --- | --- |
| Parameter | `price` in `def cost(price):` | A name in the definition |
| Argument | `15` in `cost(15)` | A value supplied by the caller |
| Local variable | `total` inside a function | A name belonging to that call |

## Calculate the price of notebooks

A notebook costs ₹25. Use the same function for two orders.

```python
def cost(price, quantity):
    total = price * quantity
    return total


print(cost(25, 3))
print(cost(25, 5))
```

**Output**

```text
75
125
```

In the first call, `price` gets 25 and `quantity` gets 3. In the second call, the quantity changes to 5.

## Compare print and return

Both functions deal with the same score. What gets stored in each variable?

```python
def show(score):
    print(score)


def double(score):
    return score * 2


a = show(6)
b = double(6)
print(a)
print(b + 1)
```

**Output**

```text
6
None
13
```

The first 6 appears while `show` is running. It has no explicit return value, so `a` gets `None`. The other function returns 12, which the caller can use in arithmetic.

## Set a default value

Most students borrow a book for seven days. Some need a different period.

```python
def loan(days=7):
    return days * 24


print(loan())
print(loan(days=2))
```

**Output**

```text
168
48
```

A default supplies a value when the caller leaves out an argument. The second call uses a keyword argument to specify two days.

## Common mistakes

> [!WARNING]
> Writing `loan` refers to the function itself. Writing `loan()` calls it. Keep calculations separate from printing when you need to reuse the result.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `def` | Start a function definition. |
| `return` | End the current call and send a result back. |
| `loan(days=2)` | Pass an argument by name. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

### Easy

- [ ] [Create a function that prints `"Hello World"`](./easy/Create%20a%20function%20that%20prints%20Hello%20World.py)
- [ ] [Create a function that accepts a name](./easy/Create%20a%20function%20that%20accepts%20a%20name.py)
- [ ] [Create an `add()` function](./easy/Create%20an%20add%28%29%20function.py)
- [ ] [Create a `subtract()` function](./easy/Create%20a%20subtract%28%29%20function.py)
- [ ] [Create a `multiply()` function](./easy/Create%20a%20multiply%28%29%20function.py)
- [ ] [Create a `divide()` function](./easy/Create%20a%20divide%28%29%20function.py)
- [ ] [Create an `is_even()` function](./easy/Create%20an%20is_even%28%29%20function.py)
- [ ] [Create a `square()` function](./easy/Create%20a%20square%28%29%20function.py)

### Medium

- [ ] Create `is_prime(number)` *(Independent practice)*
- [ ] [Create `factorial(number)`](./medium/Create%20factorial%28number%29.py)
- [ ] [Create `calculate_average(numbers)`](./medium/Create%20calculate_average%28numbers%29.py)
- [ ] Create `find_max(numbers)` without `max()` *(Independent practice)*
- [ ] Create `find_min(numbers)` without `min()` *(Independent practice)*
- [ ] [Create a vowel-counting function](./medium/Create%20a%20vowel-counting%20function.py)
- [ ] [Create a palindrome-checking function](./medium/Create%20a%20palindrome-checking%20function.py)
- [ ] [Create a string-reversing function](./medium/Create%20a%20string-reversing%20function.py)
- [ ] [Create a calculator using multiple functions](./medium/Create%20a%20calculator%20using%20multiple%20functions.py)

### Challenge

- [ ] [Create a function that accepts another function](./Challenge/Create%20a%20function%20that%20accepts%20another%20function.py)
- [ ] [Create a function that returns another function](./Challenge/Create%20a%20function%20that%20returns%20another%20function.py)
- [ ] [Build a menu-driven program using functions](./Challenge/Build%20a%20menu-driven%20program%20using%20functions.py)

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Why use a function?</summary>

It gives a task a name and lets you reuse and test the same logic with different inputs.

</details>

<details>
<summary>Can a function return more than one value?</summary>

`return low, high` packs both values into one tuple. The caller can unpack it with `a, b = limits()` if `limits` returns that pair.

</details>

<details>
<summary>What happens after return runs?</summary>

The current call ends. Ordinary statements below that return in the same block do not run.

</details>

---

[← Break and Continue](../07_Break%20and%20Continue/) · [Course index](../README.md#topic-index) · [Lists →](../09_Lists/)
