# 18. Exception Handling

[← For Loop with Else](../17_For%20Loop%20with%20Else/) · [Course index](../README.md#topic-index) · [Finally Keyword →](../19_Finally%20Keyword/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

An **exception** is a signal that something happened during execution that interrupted the normal flow of a program. **Exception handling** lets you decide how to respond to a particular problem.

## What you’ll practise

Read the exception type, choose a matching handler and separate a successful calculation from error handling.

## How does Python choose a handler?

Python runs the indented code under `try`. If an exception occurs, it skips the remaining lines in that block and looks for the first matching `except`. If none matches, the exception travels back to the caller. An unhandled exception can stop the program.

A spelling error in a keyword can prevent Python from parsing a file at all. A calculation can also run and give the wrong answer without raising any exception. You still need tests for those mistakes.

## Read a score

A student types the letter O instead of zero. Try replacing the text with `"80"`.

```python
entry = "8O"
try:
    score = int(entry)
except ValueError:
    print("Enter a whole number.")
else:
    print("Score:", score)
```

**Output**

```text
Enter a whole number.
```

The conversion fails, so Python skips `else`. With `"80"`, the conversion succeeds and the program prints the score.

## Share notebooks equally

A class has 24 notebooks. The number of groups might be missing, zero or a valid whole number.

```python
for entry in ["four", "0", "4"]:
    try:
        groups = int(entry)
        share = 24 / groups
    except ValueError:
        print("Use digits.")
    except ZeroDivisionError:
        print("Zero groups cannot share the books.")
    else:
        print("Books per group:", share)
```

**Output**

```text
Use digits.
Zero groups cannot share the books.
Books per group: 6.0
```

The first entry fails during conversion. The second converts successfully but fails during division. Only the third reaches `else`. As an extension, reject negative group counts too.

## Look up a library book

The register maps book numbers to titles. What will happen when a number is missing?

```python
books = {12: "Malgudi Days"}
try:
    print(books[19])
except KeyError as error:
    print("Missing book number:", error.args[0])
```

**Output**

```text
Missing book number: 19
```

`as error` gives the exception a local name. For this dictionary lookup, the first item in `error.args` is the missing key.

## Common mistakes

> [!WARNING]
> Keep the `try` block small. Catch the error you expect. A bare `except:` can hide an unrelated mistake and make the program harder to fix.

## Quick revision

| Term | Meaning |
| --- | --- |
| `ValueError` | A value is unsuitable, such as text that cannot be read as an integer. |
| `TypeError` | An operation receives an unsuitable type, such as adding text to a number. |
| `ZeroDivisionError` | An arithmetic operation divides by zero. |
| `IndexError` | A sequence index is out of range. |
| `KeyError` | A dictionary lookup uses a missing key. |
| `FileNotFoundError` | A requested file or directory cannot be found. |

## Practice questions

> [!TIP]
> Try each task before opening the linked example. Tick it off in your own copy when you can explain the result.

### Easy

- [ ] [Handle division by zero](./Practice/Handling%20the%20zero%20devision.py)
- [ ] [Handle invalid integer input](./Practice/Handle%20invalid%20integer%20input.py)
- [ ] [Handle invalid float input](./Practice/Handle%20invalid%20float%20input.py)
- [ ] [Handle list index errors](./Practice/Handle%20list%20index%20errors.py)
- [ ] [Handle dictionary key errors](./Practice/Handle%20dictionary%20key%20errors.py)
- [ ] [Handle file-not-found errors](./Practice/Handle%20file-not-found%20errors.py)

### Medium

- [ ] Create a calculator with exception handling *(Independent practice)*
- [ ] Create a safe integer input function *(Independent practice)*
- [ ] Create a safe division function *(Independent practice)*
- [ ] Handle multiple exception types *(Independent practice)*
- [ ] Use `else` with `try-except` *(Independent practice)*
- [ ] Explain why specific exceptions are preferred *(Independent practice)*

### Challenge

- [ ] Build an ATM with exception handling *(Independent practice)*
- [ ] Build a file reader that handles different errors *(Independent practice)*

## Theory and viva questions

Try answering aloud before opening each explanation.

<details>
<summary>Does except retry the failed line?</summary>

No. Write a loop if you want to ask for another entry.

</details>

<details>
<summary>Why put successful work in else?</summary>

Exceptions from that work will not be caught accidentally by the handlers intended for the original operation.

</details>

<details>
<summary>Can one handler catch two types?</summary>

Yes. Use `except (ValueError, TypeError):` when you can respond to both in the same way.

</details>

---

[← For Loop with Else](../17_For%20Loop%20with%20Else/) · [Course index](../README.md#topic-index) · [Finally Keyword →](../19_Finally%20Keyword/)
