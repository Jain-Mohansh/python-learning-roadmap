# 07. Break and Continue

[← Loops](../06_Loops/) · [Course index](../README.md#topic-index) · [Functions →](../08_Functions/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**Loop control statements** change what happens next inside a loop. `break` ends the nearest loop. `continue` skips the rest of the current iteration and starts the next one if there is one.

## What you’ll practise

Predict which items a loop visits, which it prints and where execution resumes.

## What happens after the statement?

Imagine calling roll numbers. If you skip one absent student, you still call the next name. If the teacher asks you to stop taking attendance, you put down the register.

| Statement | Remaining lines in this iteration | Where Python goes next |
| --- | --- | --- |
| `break` | Skipped | Past the nearest loop, including its optional `else` |
| `continue` | Skipped | To the next item in a `for` loop or the next condition check in a `while` loop |
| `pass` | Still run | To the next statement as usual |

Indentation tells you which loop a statement belongs to. In nested loops, a `break` inside the inner loop leaves the outer one running.

## Stop at roll number 3

Before you run this, decide whether the program prints 3.

```python
for roll in range(1, 6):
    if roll == 3:
        break
    print(roll)
print("Done")
```

**Output**

```text
1
2
Done
```

The test happens before the print. Python reaches 3 but leaves the loop before printing it.

## Skip roll number 3

Only one keyword changes. Which extra numbers appear now?

```python
for roll in range(1, 6):
    if roll == 3:
        continue
    print(roll)
print("Done")
```

**Output**

```text
1
2
4
5
Done
```

Roll numbers 4 and 5 still get their turns. Move the print above the test in either example and predict the difference.

## Read a short attendance register

In this sample, P means present, A means absent and X marks the end of the class register.

```python
present = 0
for entry in "PAPXP":
    if entry == "X":
        break
    if entry == "A":
        continue
    present += 1
print(present)
```

**Output**

```text
2
```

The first and third entries count. The A skips the addition. X stops the loop before it reaches the final P.

## Common mistakes

> [!WARNING]
> In a `while` loop, a `continue` placed before the only counter update may cause the loop to repeat forever. Check what changes on every path.

## Quick revision

| Term or example | Meaning |
| --- | --- |
| `break` | Stop searching once you find the item. |
| `continue` | Skip one entry and keep looking. |
| `pass` | Leave a block empty for now. |

## Practice questions

> [!TIP]
> Predict the output before running your code. Tick each question in your own copy once you can explain your answer.

- [ ] [Print numbers from 1 to 100 and stop at 50 using `break`](./Practice/Print%20numbers%20from%201%20to%20100%20and%20stop%20at%2050%20using%20break.py)
- [ ] [Search for a number in a list using `break`](./Practice/Search%20for%20a%20number%20in%20a%20list%20using%20break.py)
- [ ] [Stop a loop when the user enters `"quit"`](./Practice/Stop%20a%20loop%20when%20the%20user%20enters%20quit.py)
- [ ] [Skip multiples of 5 using `continue`](./Practice/Skip%20multiples%20of%205%20using%20continue.py)
- [ ] [Print numbers that are not divisible by 3](./Practice/Print%20numbers%20that%20are%20not%20divisible%20by%203.py)
- [ ] [Create a password attempt system](./Practice/Create%20a%20password%20attempt%20system.py)
- [ ] [Create a menu that runs until Exit is selected](./Practice/Create%20a%20menu%20that%20runs%20until%20Exit%20is%20selected.py)

## Theory and viva questions

Answer in your own words before opening each explanation.

<details>
<summary>Can break end two nested loops at once?</summary>

No. It exits only the nearest enclosing loop.

</details>

<details>
<summary>Does continue always cause another iteration?</summary>

No. The loop can run out of items or its condition can be false on the next check.

</details>

<details>
<summary>Does break end the entire program?</summary>

No. The first example still prints `Done` after the loop.

</details>

---

[← Loops](../06_Loops/) · [Course index](../README.md#topic-index) · [Functions →](../08_Functions/)
