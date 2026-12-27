# Python learning roadmap

[Start with Chapter 00](./00_Getting%20Started/) · [Course index](./README.md#topic-index) · [Upcoming chapters](#upcoming-chapters) · [Mini-projects](#mini-projects)

**Available now** — Chapter 00 and Chapters 01–28. **Up next** — Chapter 29, `map()`.

New to Python? Start with the setup guide. If you already write Python, try the checkpoint at the end of each section. Start studying where you first get stuck.

## Study checklist

Copy this checklist into your own notes. Tick a chapter when you can solve a practice question without looking at the answer and explain why it works.

### Write your first program

- [ ] [00. Getting Started](./00_Getting%20Started/)
- [ ] [01. Type Casting](./01_Type%20Casting/)
- [ ] [02. User Input](./02_User%20Input/)
- [ ] [03. Strings](./03_Strings/)
- [ ] [04. Conditional Statements](./04_Conditional%20Statements/)
- [ ] [05. Match-Case Statements](./05_Match-Case%20Statements/)

**Checkpoint** — A notebook costs ₹25. Ask how many notebooks a student wants and print the total. What happens if you forget to convert the input to a number?

### Repeat tasks and reuse code

- [ ] [06. Loops](./06_Loops/)
- [ ] [07. Break and Continue](./07_Break%20and%20Continue/)
- [ ] [08. Functions](./08_Functions/)
- [ ] [09. Lists](./09_Lists/)
- [ ] [10. Tuples](./10_Tuples/)

**Checkpoint** — Write a function that takes a list of marks and returns the number of students who scored at least 40. Test it with an empty list.

### Organise and explain your code

- [ ] [11. F-Strings](./11_F-Strings/)
- [ ] [12. Docstrings](./12_Docstrings/)
- [ ] [13. PEP 8](./13_PEP%208/)
- [ ] [14. Recursion](./14_Recursion/)
- [ ] [15. Sets](./15_Sets/)
- [ ] [16. Dictionaries](./16_Dictionaries/)

**Checkpoint** — Store student names and marks in a dictionary. Print a formatted report and use a set to find the distinct scores. What happens when two students score 85?

### Handle unexpected input

- [ ] [17. For Loop with Else](./17_For%20Loop%20with%20Else/)
- [ ] [18. Exception Handling](./18_Exception%20Handling/)
- [ ] [19. Finally Keyword](./19_Finally%20Keyword/)
- [ ] [20. Custom Errors](./20_Custom%20Errors/)
- [ ] [21. enumerate()](./21_enumerate%28%29/)

**Checkpoint** — Ask for a mark from 0 to 100. Try typing a word, then 105, then 75. Can your program explain both mistakes and accept the last value?

### Work across Python files

- [ ] [22. Virtual Environment](./22_Virtual%20Environment/)
- [ ] [23. Import in Python](./23_Import%20in%20Python/)
- [ ] [24. Main Guard](./24_Main%20Guard/)
- [ ] [25. OS Module](./25_OS%20Module/)
- [ ] [26. Local and Global Variables](./26_Local%20and%20Global%20Variables/)
- [ ] [27. File I/O](./27_File%20IO/)

**Checkpoint** — Put a score calculation in a module. Import it from another file and check that the demo stays silent. Can you update two teams’ scores without sharing one global variable?

### Work with functions and collections

- [ ] [28. Lambda Functions](./28_Lambda%20Functions/)

**Checkpoint** — Sort students by marks. What happens if two students have the same score?

## Upcoming chapters

These topics are planned. Links will appear as the guides are published.

| Chapter | Topic | What to try |
| --- | --- | --- |
| 29 | `map()` | Convert a list of marks from strings to integers. |
| 30 | `filter()` | Keep marks that meet a pass mark. |
| 31 | `reduce()` | Combine several values into one result. |
| 32 | `is` vs `==` | Compare two lists with equal contents and check their identity. |
| 33 | Introduction to OOP | Describe a student using data and actions. |
| 34 | Class | Create two objects from one class. |
| 35 | Constructor | Initialise each student’s name and roll number with `__init__`. |
| 36 | Instance and class variables | Give each student a name and share the school name. |
| 37 | Static methods | Check a mark without needing a student object. |
| 38 | Class methods | Update a shared school name using `cls`. |
| 39 | Class methods as alternative constructors | Create a student from a line of text. |
| 40 | Inheritance | Share behaviour between two related classes. |
| 41 | Getters and setters | Validate marks when they change. |
| 42 | Decorators | Record when a function runs. |
| 43 | `dir()` | Explore the names available on an object. |
| 44 | `__dict__` | Inspect stored attributes on a student instance. |
| 45 | `help()` | Look up a method’s documentation from Python. |

## Mini-projects

Try these challenges in your own folder. The suggested starting chapters show when you can build a first version.

| Project | Start after | Check your work |
| --- | --- | --- |
| Calculator | 08 | Read two numbers and an operator. Handle division by zero. |
| Number guessing game | 23 | Pick a random number, give higher or lower hints and count attempts. |
| Quiz application | 16 | Ask each question once and show the final score. Try a round with no correct answers. |
| Student management system | 27 | Add and view students. Save records, restart the program and check that the records are still there. |

[Back to the course index](./README.md#topic-index)
