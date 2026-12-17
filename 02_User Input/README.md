# 02. User Input

[← Type Casting](../01_Type%20Casting/) · [Course index](../README.md#topic-index) · [Strings →](../03_Strings/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**User input** is information someone gives a running program. Python’s `input()` displays a prompt, waits for Enter and returns what the person typed as a string.

## What you’ll practise

Ask clear questions and use the answers in calculations. In each sample run, the text after a prompt is what you type.

## Syntax

```python
answer = input("Your answer: ")
```

## Greet a classmate

Try a nickname for this example.

```python
name = input("Name: ")
print("Namaste,", name)
```

**Sample run**

```text
Name: Riya
Namaste, Riya
```

The variable `name` stores the reply. Run the same program with a different name to change the greeting.

## Count notebooks

Two sections collected notebooks for a book drive. Enter each count separately.

```python
a = int(input("Section A: "))
b = int(input("Section B: "))
print("Total:", a + b)
```

**Sample run**

```text
Section A: 18
Section B: 12
Total: 30
```

Python reads the reply first. Then `int()` converts it to a whole number. Without conversion, the two replies would join to form `1812`.

## Measure a rangoli

A rectangular space is marked out for a rangoli. Enter both measurements in metres.

```python
length = float(input("Length in metres: "))
width = float(input("Width in metres: "))
print("Square metres:", length * width)
```

**Sample run**

```text
Length in metres: 2.5
Width in metres: 2
Square metres: 5.0
```

Including the unit in each prompt helps everyone enter measurements on the same scale.

## Common mistakes

> [!WARNING]
> Entering `2.5` or an empty line at a prompt wrapped in `int()` raises `ValueError`. For the notebook example, enter whole numbers such as `12`.

## Quick revision

| Python | What it does |
| --- | --- |
| `input()` | Read a line as text. |
| `int(input())` | Read a whole number. |
| `float(input())` | Read a number that may include a decimal point. |
| `print(a, b)` | Display two values separated by a space. |

## Practice questions

> [!TIP]
> Write down a sample reply and your expected result before running each program.

Try each question before opening its link. Tick it off in your own copy when you can explain your answer.

### Easy

- [ ] [Ask the user's name and print a greeting](./easy/Ask%20the%20user%27s%20name%20and%20print%20a%20greeting.py)
- [ ] [Ask the user's age and print it](./easy/Ask%20the%20user%27s%20age%20and%20print%20it.py)
- [ ] [Ask for two numbers and print their sum](./easy/Ask%20for%20two%20numbers%20and%20print%20their%20sum.py)
- [ ] [Ask for name, age, and city and display them](./easy/Ask%20for%20name%2C%20age%2C%20and%20city%20and%20display%20them.py)
- [ ] [Ask for the user's favorite programming language](./easy/Ask%20for%20the%20user%27s%20favorite%20programming%20language.py)

### Medium

- [ ] [Create a simple calculator using user input](./medium/Create%20a%20simple%20calculator%20using%20user%20input.py)
- [ ] [Ask for marks and calculate percentage](./medium/Ask%20for%20marks%20and%20calculate%20percentage.py)
- [ ] [Ask for length and width and calculate area](./medium/Ask%20for%20length%20and%20width%20and%20calculate%20area.py)
- [ ] [Ask for Celsius and convert it to Fahrenheit](./medium/Ask%20for%20Celsius%20and%20convert%20it%20to%20Fahrenheit.py)
- [ ] [Ask for principal, rate, and time and calculate simple interest](./medium/Ask%20for%20principal%2C%20rate%2C%20and%20time%20and%20calculate%20simple%20interest.py)

### Challenge

- [ ] [Build a menu-driven calculator](./Challenge/Build%20a%20menu-driven%20calculator.py)
- [ ] [Build a simple ATM menu using user input](./Challenge/Build%20a%20simple%20ATM%20menu%20using%20user%20input.py)

## Theory and viva questions

<details>
<summary>What does input() return when you type 42?</summary>

The string `"42"`.

</details>

<details>
<summary>What if you press Enter without typing anything?</summary>

You get an empty string, `""`.

</details>

<details>
<summary>Should you convert every reply that contains digits?</summary>

Keep identifiers such as `"007"` as text when their exact spelling matters.

</details>

---

[← Type Casting](../01_Type%20Casting/) · [Course index](../README.md#topic-index) · [Strings →](../03_Strings/)
