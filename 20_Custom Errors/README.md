# 20. Custom Errors

[← Finally Keyword](../19_Finally%20Keyword/) · [Course index](../README.md#topic-index) · [enumerate() →](../21_enumerate%28%29/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **custom exception** is an exception type you define to describe a problem in your own program. For example, a test score of 105 is a valid integer, but it breaks the rule for a test marked out of 100.

## What you’ll practise

Define an exception, raise it when a rule fails and catch it where you can give the user a useful response.

## When is a custom exception useful?

A built-in `ValueError` is often enough for a simple check. A separate type helps when the caller needs to distinguish two problems that require different responses.

In `class InvalidMarksError(ValueError):`, the new class inherits from `ValueError`. Inheritance means the new exception is also a kind of value error. The handler for the more specific error must come first.

| Action | What Python does |
| --- | --- |
| Define a class | Creates a new type of exception. |
| `raise` | Signals the problem and interrupts the current path. |
| `except` | Handles a matching exception. |

## Define a rule for marks

The class needs no extra behaviour here. The keyword `pass` gives it an empty body.

```python
class InvalidMarksError(ValueError):
    pass


try:
    marks = 105
    if not 0 <= marks <= 100:
        raise InvalidMarksError("Marks must be from 0 to 100.")
except InvalidMarksError as error:
    print(error)
```

**Output**

```text
Marks must be from 0 to 100.
```

Defining the class alone does not raise an error. The `raise` line runs only when the score is outside the allowed range.

## Distinguish a typing mistake from a score outside the range

Which entries fail during conversion? Which fail after conversion?

```python
class InvalidMarksError(ValueError):
    pass


def read_marks(text):
    marks = int(text)
    if not 0 <= marks <= 100:
        raise InvalidMarksError("Check the maximum marks.")
    return marks


for entry in ["ten", "101", "100"]:
    try:
        print(read_marks(entry))
    except InvalidMarksError as error:
        print(error)
    except ValueError:
        print("Use a whole number.")
```

**Output**

```text
Use a whole number.
Check the maximum marks.
100
```

`"ten"` fails inside `int()`. The entry `"101"` converts to a number but fails the range check. The upper boundary, 100, is valid.

## Protect the last library copy

The library can issue a book only if a copy is available. Check the rule before changing the count.

```python
class NoCopyLeftError(Exception):
    pass


copies = 1
for student in ["Asha", "Kabir"]:
    try:
        if copies == 0:
            raise NoCopyLeftError("Join the waiting list.")
        copies -= 1
        print(student, "borrowed a copy.")
    except NoCopyLeftError as error:
        print(f"{student}: {error}")
print("Copies left:", copies)
```

**Output**

```text
Asha borrowed a copy.
Kabir: Join the waiting list.
Copies left: 0
```

The second request leaves the count at zero. Checking before subtraction prevents the count from becoming negative.

## Common mistakes

> [!WARNING]
> If you catch `ValueError` first, it also catches `InvalidMarksError` in the marks example. Python runs only the first matching handler.

## Quick revision

| Term | Meaning |
| --- | --- |
| `Exception` | Common base class for application errors. |
| `raise` | Signal an exception. |
| `except ... as error` | Give the caught exception a name. |
| `pass` | Provide an empty body when no extra behaviour is needed. |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off in your own copy when you can explain the result.

Try `0`, `-100`, `5000` and `5001` in the withdrawal exercise. Which entries leave the balance unchanged? Which one raises `InsufficientBalanceError`?

- [ ] [Create `InvalidAgeError`](./Practice/Custom_age_error.py)
- [ ] [Raise the age error when the input fails the example’s age check](./Practice/Custom_age_error.py)
- [ ] [Create `InsufficientBalanceError`](./Practice/InsufficientBalanceError.py)
- [ ] [Use the error in a withdrawal example](./Practice/InsufficientBalanceError.py)
- [ ] [Create a custom error for an incorrect password](./Practice/passworderror.py)
- [ ] [Create a custom exception for invalid marks](./Practice/invalidmarks.py)
- [ ] [Handle custom exceptions using `try-except`](./Practice/main_exceptionhandling.py)

## Theory and viva questions

Try answering aloud before opening each explanation.

<details>
<summary>Why do exception names often end in Error?</summary>

It is a naming convention that makes error types easier to recognise.

</details>

<details>
<summary>Can the function that detects the error leave handling to another function?</summary>

Yes. The marks example raises inside `read_marks` and handles the problem in the calling loop.

</details>

<details>
<summary>How would you test the marks rule?</summary>

Try −1, 0, 100 and 101 to test both boundaries. Also try text such as `"ten"` to check conversion separately.

</details>

---

[← Finally Keyword](../19_Finally%20Keyword/) · [Course index](../README.md#topic-index) · [enumerate() →](../21_enumerate%28%29/)
