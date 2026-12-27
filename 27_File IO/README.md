# 27. File I/O

[← Local and Global Variables](../26_Local%20and%20Global%20Variables/) · [Course index](../README.md#topic-index) · [Lambda Functions →](../28_Lambda%20Functions/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

**File I/O** means file input and output. Reading a file brings information into your program. Writing saves information so you can use it after the program closes.

## What you’ll practise

Save a reminder, read it back and add a second line. Then build a notes app and three small programs that remember records between runs.

## Save your first note

Open a terminal in this chapter’s folder. Try the following code in a new Python file. The temporary folder gives you a fresh place to practise each time.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Revise loops\n")

    with open(path, "a", encoding="utf-8") as file:
        file.write("Solve two questions\n")

    with open(path, "r", encoding="utf-8") as file:
        print(file.read(), end="")
```

**Output**

```text
Revise loops
Solve two questions
```

The first block writes a line. The second adds another line at the end. The third reads both lines. Each `with open(...)` closes its file when the block ends. The outer block removes the temporary folder when you finish.

**Try it yourself.** Change only the second mode from `"a"` to `"w"`. Which line survives?

<details>
<summary>Check your answer</summary>

Only `Solve two questions` remains. Opening an existing file in write mode clears it before you write.

</details>

## Read the same file three ways

Most short exercises start with these two lines, each ending in a newline.

```text
Python is fun.
I like Python.
```

| Method on a freshly opened file | What you get |
| --- | --- |
| `read()` | One string containing both lines |
| `readline()` | The first line, including its newline |
| `readlines()` | A list containing the two lines |

Reading moves the file position forward. If you call `readline()` and then `read()` on the same file, the second call returns only the remaining text.

## Run the examples

From this chapter’s folder, run `py medium/count_words.py` on Windows or `python3 medium/count_words.py` on macOS or Linux. You should see `Words: 6`. The character counter includes spaces, punctuation and both newline characters.

## Keep data between runs

The first 14 exercises use temporary files. The four apps below save data in `practice_data` inside this chapter. The repository ignores this folder. Use fictional details because the files store plain text.

| Program | Try it |
| --- | --- |
| `medium/notes.py` | Choose 1, enter a reminder and choose 3. Restart and choose 2 to read it. |
| `Challenge/contacts.py` | Add Asha with a sample number such as 00123. Search for `ash`. |
| `Challenge/expenses.py` | Add a ₹25 notebook and a ₹10 pen. Choose 2 to see a total of ₹35. Enter whole rupees. |
| `Challenge/students.py` | Add roll number 07, name Dev and marks 85. Try entering 07 again. |

The three challenges use CSV files. Each row represents one record. Python’s `csv.writer` handles commas inside fields, so an item like `Pen, blue` stays in one column. Open one app at a time and use its menu to add records.

## Common mistakes

> [!WARNING]
> Use `"w"` only when you intend to replace the contents. Use `"x"` to create a new file without overwriting one.

- If you get `FileNotFoundError`, check the path and the folder where you started Python.
- Add `\n` when you want the next note to start on a new line.
- Use `encoding="utf-8"` consistently when reading and writing text such as Hindi notes.

## Quick revision

| Mode | Action | If the file is missing |
| --- | --- | --- |
| `r` | Read | Raises `FileNotFoundError` |
| `w` | Replace contents | Creates the file |
| `a` | Add at the end | Creates the file |
| `x` | Create only if new | Creates the file |

## Practice questions

> [!TIP]
> Predict the output before opening a solution. For each app, close it and reopen it to check what it saved.

### Easy

- [ ] [Create a text file](./easy/create_file.py)
- [ ] [Write text to a file](./easy/write_file.py)
- [ ] [Read an entire file](./easy/read_file.py)
- [ ] [Read one line](./easy/read_line.py)
- [ ] [Read all lines](./easy/read_lines.py)
- [ ] [Append text to a file](./easy/append_text.py)
- [ ] [Use `with open(...)`](./easy/with_open.py)

### Medium

- [ ] [Count lines in a file](./medium/count_lines.py)
- [ ] [Count words in a file](./medium/count_words.py)
- [ ] [Count characters in a file](./medium/count_characters.py)
- [ ] [Search for a word in a file](./medium/search_word.py)
- [ ] [Replace a word in a file](./medium/replace_word.py)
- [ ] [Copy one file to another](./medium/copy_file.py)
- [ ] [Merge two text files](./medium/merge_files.py)
- [ ] [Create a notes application using files](./medium/notes.py)

### Challenge

- [ ] [Build a file-based contact manager](./Challenge/contacts.py)
- [ ] [Build a file-based expense tracker](./Challenge/expenses.py)
- [ ] [Build a file-based student database](./Challenge/students.py)

## Theory and viva questions

<details>
<summary>Why use a with block?</summary>

It closes the file when the block ends, even if an exception interrupts the work.

</details>

<details>
<summary>Why can a second read return an empty string?</summary>

The first read may have reached the end. Use `file.seek(0)` to return to the start while the file is open.

</details>

<details>
<summary>Why keep phone numbers as strings?</summary>

A phone number is an identifier. Converting `00123` to an integer loses the leading zeros.

</details>

---

[← Local and Global Variables](../26_Local%20and%20Global%20Variables/) · [Course index](../README.md#topic-index) · [Lambda Functions →](../28_Lambda%20Functions/)
