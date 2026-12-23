# 24. Main Guard — `if __name__ == "__main__":`

[← Import in Python](../23_Import%20in%20Python/) · [Course index](../README.md#topic-index) · [OS Module →](../25_OS%20Module/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A **main guard** is an `if` statement that lets you run a block of code when you start a Python file directly and skip that block when you import the file.

Python sets a special variable called `__name__` for each module. Its value tells us how the module is being used.

## What you’ll practise

Run two greeting programs, import both and find out why only one greets Riya during import. Then use a calculator to prepare a stationery bill.

## Run the files directly

Open a terminal in this chapter’s [Practice](./Practice/) folder. On Windows, use `py` in place of `python3` in the commands below.

Compare [greeting.py](./Practice/greeting.py) with [guarded_greeting.py](./Practice/guarded_greeting.py). Both files define the same function.

```python
def greet(name):
    return "Namaste, " + name + "!"
```

The first file calls the function straight away.

```python
print(__name__)
print(greet("Riya"))
```

The second file checks `__name__` first.

```python
if __name__ == "__main__":
    print(__name__)
    print(greet("Riya"))
```

Run each file separately.

```bash
python3 greeting.py
python3 guarded_greeting.py
```

**Output of each program**

```text
__main__
Namaste, Riya!
```

Both files print the same greeting because each one gets the value `"__main__"` when you run it directly.

## What changes during import?

Open [import_greeting.py](./Practice/import_greeting.py). Before running it, predict how many times Riya’s name will appear.

```python
import greeting
import guarded_greeting

print("Name of the second module:", guarded_greeting.__name__)
print(guarded_greeting.greet("Aman"))
```

Run `python3 import_greeting.py`.

**Output**

```text
greeting
Namaste, Riya!
Name of the second module: guarded_greeting
Namaste, Aman!
```

1. Python imports `greeting`. Its two print statements run, so you see the module name and Riya’s greeting.
2. Python imports `guarded_greeting`. Its name is `"guarded_greeting"`, so the condition is false. Both indented lines are skipped.
3. The last two lines of `import_greeting.py` print the second module’s name and greet Aman. The function is available because we defined it outside the guard.

## Reuse a calculator

Run `python3 calculator.py`. The [calculator](./Practice/calculator.py) defines four functions and keeps the example calculations under the main guard.

```text
Sum: 16
Difference: 8
Product: 48
Quotient: 3.0
```

Now suppose you buy three notebooks for ₹25 each and pay ₹100. How much change should you get?

[notebook_bill.py](./Practice/notebook_bill.py) uses two of the calculator functions.

```python
from calculator import multiply, subtract

cost = multiply(3, 25)
change = subtract(100, cost)

print("Total: Rs", cost)
print("Change: Rs", change)
```

Run `python3 notebook_bill.py`. Only the bill appears.

```text
Total: Rs 75
Change: Rs 25
```

**Try it yourself.** Change the number of notebooks to four. Predict the change before running the program again.

## Common mistakes

> [!WARNING]
> Keep reusable functions outside the guard. If you put `def multiply(a, b):` inside it, importing `multiply` from that file will fail.

- Use two underscores on each side of `name` and `main`.
- Write `==` to compare the values.
- Indent every line you want Python to skip during import.

## Quick revision

| How you use `calculator.py` | Its `__name__` | Does the demo run? |
| --- | --- | --- |
| `python3 calculator.py` | `"__main__"` | Yes |
| `import calculator` | `"calculator"` | No |
| `from calculator import multiply` | `"calculator"` | No |

## Practice questions

> [!TIP]
> Try each task before opening the linked file. Tick it off when you can explain the output.

- [ ] [Create a Python file containing a function](./Practice/greeting.py)
- [ ] [Add `if __name__ == "__main__":`](./Practice/guarded_greeting.py)
- [ ] [Run the file directly](./Practice/guarded_greeting.py)
- [ ] [Import the file into another file](./Practice/import_greeting.py)
- [ ] [Observe what happens during import](./Practice/import_greeting.py)
- [ ] [Create a reusable calculator module](./Practice/calculator.py)
- [ ] [Put test/demo code under the main guard](./Practice/calculator.py)

## Theory and viva questions

<details>
<summary>Does Python skip the whole file during import?</summary>

No. On the first import, Python runs the top-level statements, including function definitions. The main guard checks the module name and skips its indented block.

</details>

<details>
<summary>Do we need a function called main()?</summary>

No. You can put a few statements directly under the guard. For a longer program, you can group those statements in a function called `main()` and call it under the guard.

</details>

<details>
<summary>What happens if you remove the guard and move the calculator demo to the left margin?</summary>

The first import of `calculator` will print all four example results before the bill. The bill calculations will still work.

</details>

---

[← Import in Python](../23_Import%20in%20Python/) · [Course index](../README.md#topic-index) · [OS Module →](../25_OS%20Module/)
