# 00. Getting Started

[Course index](../README.md#topic-index) · [Type Casting →](../01_Type%20Casting/)

[Definition](#definition) · [Setup](#set-up-python-and-vs-code) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**Python** is a programming language. You write instructions in a text file ending in `.py`. A program called the **Python interpreter** reads those instructions and runs them.

## What you’ll practise

Write a greeting, store your name in a variable and calculate the cost of three notebooks. You can start with an empty folder. All six examples work without extra packages.

## Set up Python and VS Code

1. **Check for Python.** Open PowerShell on Windows or Terminal on macOS or Linux. Type the command for your system and press Enter.

   | System | Command |
   | --- | --- |
   | Windows | `py --version` or `python --version` |
   | macOS or Linux | `python3 --version` |

2. **Install Python if needed.** If you see Python 3.10 or newer, continue to step 3. On Windows or macOS, download a stable release from [Python.org](https://www.python.org/downloads/) and run the installer. On Linux, use your distribution’s package manager to install Python 3. Reopen the terminal and check the version again.
3. **Install the editor.** Download [VS Code](https://code.visualstudio.com/download). Open **Extensions**, search for **Python** and install the extension published by Microsoft.
4. **Open a folder.** Create a folder called `PythonPractice`. In VS Code, choose **File → Open Folder** and select it.
5. **Choose Python.** Press **F1**, type `Python: Select Interpreter` and choose the version you checked above.

See the [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial) for screenshots.

## Run your first program

In VS Code, create a file called `hello_world.py`. Type the line below, save the file and click **Run Python File** in the top-right corner of the editor.

```python
print("Hello, World!")
```

**Output**

```text
Hello, World!
```

`print()` displays a value in the terminal. The quotes tell Python that `Hello, World!` is text. Try changing `World` to your name. Save and run again.

**Prefer the terminal?** Open **Terminal → New Terminal** in VS Code. Run `py hello_world.py` on Windows or `python3 hello_world.py` on macOS or Linux. If you used `python --version` earlier, use `python hello_world.py`.

## Variables

A **variable** is a name you give to a value. The `=` sign assigns the value on the right to the name on the left.

```python
name = "Asha"
class_number = 8

print("Name:", name)
print("Class:", class_number)
```

**Output**

```text
Name: Asha
Class: 8
```

What would happen if you wrote `print("name")` instead of `print(name)`? The first prints the word `name`. The second looks up the variable and prints `Asha`.

## Comments

A comment helps someone reading the code. Python ignores the part of a line after `#` when the symbol is outside a string.

```python
# Asha has 5 pencils and gives 2 to her friend.
print(5 - 2)
```

**Output**

```text
3
```

## Four common data types

A **data type** tells you what kind of value you have. Use `type()` to check it.

| Type | Example | Meaning |
| --- | --- | --- |
| `int` | `8` | Whole number |
| `float` | `12.5` | Number with a decimal point |
| `str` | `"08"` | Text, such as a roll number with a leading zero |
| `bool` | `True` or `False` | A true or false value |

```python
print(type(8))
print(type(12.5))
print(type("08"))
print(type(True))
```

**Output**

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

## Indentation

**Indentation** means adding spaces at the beginning of a line. Python uses these spaces to group instructions. Here, only the first `print()` depends on whether the homework is complete.

```python
homework_done = True

if homework_done:
    print("Homework complete")

print("School day over")
```

**Output**

```text
Homework complete
School day over
```

Change `True` to `False`. Only `School day over` will appear. The last line starts at the left margin, so it runs either way.

## Try a stationery bill

One notebook costs ₹25. How much do three cost? Use `*` to multiply and commas inside `print()` to display several values on one line.

```python
price = 25
quantity = 3
total = price * quantity

print("Total:", total, "rupees")
```

**Output**

```text
Total: 75 rupees
```

**Try it yourself.** Change the price to ₹30 and the quantity to 4. Predict the total before running the program.

<details>
<summary>Check your answer</summary>

You should see `Total: 120 rupees`. The calculation stays the same when you change the price or quantity.

</details>

## Common mistakes

| What you see | What to check |
| --- | --- |
| Command not found or not recognised | Reopen the terminal and try the version check again. |
| Can’t open file | Check that the terminal is in the folder containing your file and that the name ends in `.py`, not `.py.txt`. |
| `SyntaxError` | Check the closing quote and parenthesis in `print("Hello, World!")`. |
| `NameError` | Check your spelling. Python treats `price` and `Price` as different names. |
| `IndentationError` | Use four spaces before the line inside the `if` block. |

## Quick revision

| Code | What it does |
| --- | --- |
| `price = 25` | Gives the value 25 the name price. |
| `print(price)` | Displays 25. |
| `type(price)` | Returns the type of the value. |
| `# Cost of one notebook` | Leaves a note for the reader. |

## Practice questions

> [!TIP]
> Write your own solution in `PythonPractice` first. Open each link to compare your work. In later chapters, try the viva questions before expanding the answers.

- [ ] [Print Hello, World!](./Practice/hello_world.py)
- [ ] [Store a name and a class number in two variables.](./Practice/variables.py)
- [ ] [Explain a calculation using a comment.](./Practice/comments.py)
- [ ] [Check the types of four values.](./Practice/data_types.py)
- [ ] [Print a message when the homework is complete.](./Practice/indentation.py)
- [ ] [Calculate and print the cost of three notebooks.](./Practice/print_function.py)

## Theory and viva questions

<details>
<summary>What is the difference between VS Code and Python?</summary>

VS Code is the editor where you write the instructions. The Python interpreter runs them. You can also use another text editor.

</details>

<details>
<summary>Why does the program print 75 without quotation marks around total?</summary>

Python looks up the value stored in `total`. If you write `"total"`, it prints that word instead.

</details>

<details>
<summary>What will print("25" + "15") display?</summary>

It displays `2515` because both values are strings. In the next chapter, you’ll convert them to numbers so you can add them.

</details>

---

[Course index](../README.md#topic-index) · [Type Casting →](../01_Type%20Casting/)
