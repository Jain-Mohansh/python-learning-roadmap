<h1 align="center"><img src="./assets/python-learning-roadmap.png" width="100%" alt="Python Learning Roadmap — Learn by solving problems."></h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.10 or newer">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-8250DF" alt="MIT license"></a>
  <a href="https://github.com/Jain-Mohansh/python-learning-roadmap/stargazers"><img src="https://img.shields.io/github/stars/Jain-Mohansh/python-learning-roadmap?style=flat-square" alt="GitHub stars"></a>
</p>

<p align="center"><strong>31 chapter guides · 314 Python files in chapters</strong></p>

[Start learning](./00_Getting%20Started/) · [Run your first program](#run-a-program) · [All chapters](#topic-index) · [Learning roadmap](./ROADMAP.md) · [Practice challenges](#practice-challenges)

Learn Python by calculating the cost of notebooks, keeping score in a cricket match and building a contact manager. Each chapter includes worked examples, practice tasks and questions for viva revision.

## Try this first

Two notebooks cost ₹25 and ₹15. Someone entered both prices as text. What will each line print?

```python
first = "25"
second = "15"

print(first + second)
print(int(first) + int(second))
```

<details>
<summary>Check your answer</summary>

```text
2515
40
```

The first line joins two strings. The second converts both prices to integers before adding them. Now try changing `"25"` to `"25.50"`. Use `float()` to read decimal text. Try it with both prices and predict the new total.

[Review type casting](./01_Type%20Casting/)

</details>

## Topic index

**For theory and viva revision**, open a guide, read the definition and trace an example by hand. Try answering the questions at the end before expanding the answers.

**For coding practice**, pick a question and write your own solution first. Run it with a different input before comparing it with the linked Python file.

### 00–05 · Getting started, values, input and decisions

| Topic | What you’ll practise |
| --- | --- |
| [00. Getting Started](./00_Getting%20Started/) | Set up Python, run your first program and calculate a notebook bill. |
| [01. Type Casting](./01_Type%20Casting/) | Convert the text `"25"` into a number you can add. |
| [02. User Input](./02_User%20Input/) | Read two marks from the keyboard and calculate their sum. |
| [03. Strings](./03_Strings/) | Keep the leading zeros in a roll number like `"007"`. |
| [04. Conditional Statements](./04_Conditional%20Statements/) | Decide which team won a cricket match or whether it ended in a tie. |
| [05. Match-Case Statements](./05_Match-Case%20Statements/) | Use a menu choice to select a canteen snack. |

### 06–10 · Loops, functions and sequences

| Topic | What you’ll practise |
| --- | --- |
| [06. Loops](./06_Loops/) | Build a multiplication table and trace a running total. |
| [07. Break and Continue](./07_Break%20and%20Continue/) | Stop a search or skip one entry in a register. |
| [08. Functions](./08_Functions/) | Explain why printing a result and returning it behave differently. |
| [09. Lists](./09_Lists/) | Correct a cricket score while keeping the balls in order. |
| [10. Tuples](./10_Tuples/) | Unpack a room number and a desk number from one pair. |

### 11–16 · Formatting, code style and data structures

| Topic | What you’ll practise |
| --- | --- |
| [11. F-Strings](./11_F-Strings/) | Display a price in rupees with two decimal places. |
| [12. Docstrings](./12_Docstrings/) | Write a function description that appears in `help()`. |
| [13. PEP 8](./13_PEP%208/) | Make a stationery bill calculation easier to read. |
| [14. Recursion](./14_Recursion/) | Trace the calls and returns in `factorial(3)`. |
| [15. Sets](./15_Sets/) | Find students who play both kabaddi and kho-kho. |
| [16. Dictionaries](./16_Dictionaries/) | Look up a student’s marks by roll number. |

### 17–21 · Loop behaviour, exceptions and enumeration

| Topic | What you’ll practise |
| --- | --- |
| [17. For Loop with Else](./17_For%20Loop%20with%20Else/) | Use `else` when a search ends without a `break`. |
| [18. Exception Handling](./18_Exception%20Handling/) | Handle invalid input and division by zero. |
| [19. Finally Keyword](./19_Finally%20Keyword/) | Run cleanup code after a `try` block. |
| [20. Custom Errors](./20_Custom%20Errors/) | Raise an exception when a value breaks a rule. |
| [21. enumerate()](./21_enumerate%28%29/) | Track a position and its value as you loop. |

### 22–27 · Environments, modules, files and scope

| Topic | What you’ll practise |
| --- | --- |
| [22. Virtual Environment](./22_Virtual%20Environment/) | Create two environments and check where packages are installed. |
| [23. Import in Python](./23_Import%20in%20Python/) | Import functions and write a module to calculate total and average marks. |
| [24. Main Guard](./24_Main%20Guard/) | Run a calculator demo directly and import its functions without printing the demo. |
| [25. OS Module](./25_OS%20Module/) | Work with paths and build a command-line file explorer. |
| [26. Local and Global Variables](./26_Local%20and%20Global%20Variables/) | Trace a cricket score and decide when to return a value or use `global`. |
| [27. File I/O](./27_File%20IO/) | Save notes and build a contact manager, expense tracker and student database. |

### 28–30 · Lambda functions, map() and filter()

| Topic | What you’ll practise |
| --- | --- |
| [28. Lambda Functions](./28_Lambda%20Functions/) | Sort a class list by marks and compare map and filter. |
| [29. map()](./29_map%28%29/) | Convert marks to numbers and calculate notebook costs from two lists. |
| [30. filter()](./30_filter%28%29/) | Pick passing marks and search a class register by first letter. |

## Run a program

New to Python? [Set up Python and VS Code](./00_Getting%20Started/#set-up-python-and-vs-code) first.

Use Python 3.10 or newer for the `match` examples. If you already have the repository on your computer, open its main folder in VS Code and launch the terminal. Otherwise, download and extract the ZIP from **Code → Download ZIP**, or clone it with Git.

```bash
git clone https://github.com/Jain-Mohansh/python-learning-roadmap.git
cd python-learning-roadmap
```

Run [Hello World](./00_Getting%20Started/Practice/hello_world.py) from the repository root.

**Windows**

```powershell
py "00_Getting Started/Practice/hello_world.py"
```

**macOS or Linux**

```bash
python3 "00_Getting Started/Practice/hello_world.py"
```

You should see `Hello, World!`. Change `World` to your name, save the file and run it again.

## Practice challenges

| Open an example | Extend it yourself |
| --- | --- |
| [Palindrome checker](./03_Strings/medium/Check%20whether%20a%20string%20is%20a%20palindrome.py) | Make `Naman` pass even with a capital N. |
| [Contact manager](./16_Dictionaries/Challenge/Build%20a%20contact%20manager%20using%20dictionaries.py) | Find a contact even if the search uses different capital letters. |
| [Student management system](./16_Dictionaries/Challenge/Build%20a%20student%20management%20system.py) | Add an option to update marks without changing the student’s name. |

[Back to all chapters](#topic-index)

## About this repository

I’m Mohansh Jain. I started this repository to keep track of my Python practice. I mark a problem complete when I can solve it on my own and explain why the solution works.

## Contributing

Found a confusing explanation or a program that gives the wrong answer? [Open an issue](https://github.com/Jain-Mohansh/python-learning-roadmap/issues/new) or follow the [contribution guide](./CONTRIBUTING.md) to suggest a fix or add a practice question.

## License

Copyright © 2026 Mohansh Jain. Released under the [MIT License](./LICENSE).
