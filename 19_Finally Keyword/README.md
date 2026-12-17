# 19. Finally Keyword

[← Exception Handling](../18_Exception%20Handling/) · [Course index](../README.md#topic-index) · [Custom Errors →](../20_Custom%20Errors/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

The **finally clause** contains code that Python runs as it leaves a `try` statement, including when an exception is travelling to a caller or a function is about to return.

## What you’ll practise

Trace the order of execution on success and failure, and decide when to use `finally` or a `with` block.

## What belongs in each block?

Suppose a quiz program reads a result and records that the attempt has ended. A success message belongs only on the successful path. The closing message belongs on both paths.

| Clause | Purpose |
| --- | --- |
| `try` | Attempt the operation. |
| `except` | Respond to a matching exception. |
| `else` | Run after the try block completes normally. |
| `finally` | Do cleanup before leaving the statement. |

## Trace two quiz attempts

Read each entry and predict which messages appear.

```python
for entry in ["9", "nine"]:
    try:
        score = int(entry)
    except ValueError:
        print("Invalid score")
    else:
        print("Score:", score)
    finally:
        print("Attempt ended")
```

**Output**

```text
Score: 9
Attempt ended
Invalid score
Attempt ended
```

The first attempt goes through `try → else → finally`. The second goes through `try → except → finally`.

## Issue a sports kit

The function has already chosen a return value. Which message reaches the screen first?

```python
def issue_kit():
    try:
        return "Kit issued"
    finally:
        print("Register closed")


print(issue_kit())
```

**Output**

```text
Register closed
Kit issued
```

Python runs the cleanup before giving the return value to the caller. The outer print runs last.

## Follow an exception to the caller

This example uses an in-memory text file so you can run it without creating a file on disk.

```python
from io import StringIO


def read_score():
    sheet = StringIO("absent")
    try:
        return int(sheet.read())
    finally:
        sheet.close()
        print("Closed:", sheet.closed)


try:
    read_score()
except ValueError:
    print("No numeric score")
```

**Output**

```text
Closed: True
No numeric score
```

The conversion raises `ValueError`. Cleanup happens first. The caller then handles the exception. For everyday file reading, `with open(...)` closes the file for you when the block ends.

## Common mistakes

> [!WARNING]
> Avoid a `return` in `finally`. It can replace a result or hide an exception. Keep the cleanup simple and avoid reporting success there.

## Quick revision

| Term | Meaning |
| --- | --- |
| Successful operation | The optional else block runs before finally. |
| Handled error | The matching handler runs before finally. |
| Unhandled error | After normal cleanup the exception continues to the caller. |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off in your own copy when you can explain the result.

Run the file example from the `Practice` folder so Python can find [file.txt](./Practice/file.txt).

- [ ] [Write a `try-except-finally` program](./Practice/safe_division_calculator.py)
- [ ] Verify `finally` executes after successful execution *(Independent practice)*
- [ ] Verify `finally` executes after an exception *(Independent practice)*
- [ ] [Use `finally` in file handling](./Practice/FileHandling_finally.py)
- [ ] Explain why `finally` is useful for cleanup *(Independent practice)*

## Theory and viva questions

Try answering aloud before opening each explanation.

<details>
<summary>Can try have finally without except?</summary>

Yes. The file example leaves error handling to the caller.

</details>

<details>
<summary>Does finally handle the exception automatically?</summary>

No. A matching handler is still needed if you want to recover from it.

</details>

<details>
<summary>Is cleanup guaranteed if the computer loses power?</summary>

No. Python must still be running to execute the block. Abrupt process termination can prevent cleanup.

</details>

---

[← Exception Handling](../18_Exception%20Handling/) · [Course index](../README.md#topic-index) · [Custom Errors →](../20_Custom%20Errors/)
