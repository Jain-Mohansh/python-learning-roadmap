# 25. OS Module

[← Main Guard](../24_Main%20Guard/) · [Course index](../README.md#topic-index) · [Local and Global Variables →](../26_Local%20and%20Global%20Variables/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

The **`os` module** is part of Python’s standard library. It lets a program work with the operating system. You can use it to find your current folder, list files or rename a folder.

## What you’ll practise

Find a file, check its size and organise some sample notes. Then combine these steps in a small file explorer that runs in the terminal.

## Where does Python look for a file?

Suppose you saved `maths.txt` in a folder called `Notes`. You can see the file on your laptop, but Python says it cannot find it. Which folder is Python starting from?

```python
import os

print(os.getcwd())
```

This prints the **current working directory**. A relative path starts here. The working directory can differ from the folder containing your script.

| Path | Meaning |
| --- | --- |
| `.` | Current folder |
| `..` | Parent folder |
| `os.path.join("Notes", "maths.txt")` | A file inside the Notes folder, relative to the current folder |
| `os.path.abspath("Notes")` | The full path to Notes, even if the folder does not exist |

## Check a file and a folder

Open a terminal in this chapter’s [Practice](./Practice/) folder. Run `py current_directory.py` on Windows or `python3 current_directory.py` on macOS or Linux. Check that the printed path ends in `Practice`.

Try this in the same folder.

```python
import os

print(os.path.isfile("current_directory.py"))
print(os.path.isdir("current_directory.py"))
```

**Output**

```text
True
False
```

The same path gives two answers because the first question asks whether it is a file and the second asks whether it is a directory. Try replacing the filename with `"."` and predict both answers.

## Rename and delete sample files

> [!WARNING]
> `os.remove()` can permanently delete a file. The examples for tasks 5–8 create their own temporary folders. Keep the sample paths inside those folders.

In [delete_file.py](./Practice/delete_file.py), we create a rough copy before deleting it.

```python
import os
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = os.path.join(folder, "rough.txt")

    with open(path, "w") as file:
        file.write("Rough work")

    print("Before:", os.listdir(folder))
    os.remove(path)
    print("After:", os.listdir(folder))
```

**Output**

```text
Before: ['rough.txt']
After: []
```

The empty list tells us the folder is still there but contains no entries. When the outer `with` block ends, Python cleans up the temporary folder. This is why you won’t see a new folder after the program finishes.

## Mini-project — File explorer

From `Practice`, run `py file_explorer.py` on Windows or `python3 file_explorer.py` on macOS or Linux.

| Choose | Try this |
| --- | --- |
| 1 | List files and folders. |
| 2 | Enter a folder name to open it. |
| 3 | Go up to the parent folder. |
| 4 | Search for part of a name in the current folder. |
| 5 | Enter a filename to see its size in bytes. |
| 6 | Exit. |

**Try it yourself.** Choose 3 to move up from `Practice`. Choose 4 and type `readme`. You should see `[File] README.md`. Choose 2 and enter `Practice` to go back. Now use option 5 to check the size of `file_explorer.py`.

The explorer keeps the folder path in `current`. Moving around changes that variable. The explorer leaves your files and folders untouched.

## Common mistakes

- If a file check returns `False`, print `os.getcwd()` and check the spelling of the path.
- `os.listdir()` returns names. When listing a different folder, join each name to the folder path before checking it.
- `os.mkdir()` raises `FileExistsError` if the path already exists.

## Quick revision

| Function | Use |
| --- | --- |
| `os.getcwd()` | Find the working directory. |
| `os.listdir(path)` | List the names inside a directory. |
| `os.path.join(folder, name)` | Combine path parts using the system’s separator. |
| `os.path.isfile(path)` and `os.path.isdir(path)` | Check the type of an entry. |
| `os.mkdir(path)` | Create a directory. |
| `os.rename(old, new)` | Rename a file or directory. |
| `os.remove(path)` | Delete a file. |
| `os.path.getsize(path)` | Read the size in bytes. |

## Practice questions

> [!TIP]
> Try each task before opening its solution. For tasks 5–8, use a temporary folder and sample files.

- [ ] [Print the current working directory](./Practice/current_directory.py)
- [ ] [List files in a directory](./Practice/list_files.py)
- [ ] [Check whether a file exists](./Practice/check_file.py)
- [ ] [Check whether a directory exists](./Practice/check_directory.py)
- [ ] [Create a directory](./Practice/create_directory.py)
- [ ] [Rename a directory](./Practice/rename_directory.py)
- [ ] [Rename a file](./Practice/rename_file.py)
- [ ] [Delete a file](./Practice/delete_file.py)
- [ ] [Get file size](./Practice/file_size.py)
- [ ] [Practice using `os.path`](./Practice/path_parts.py)
- [ ] [Build a basic command-line file explorer](./Practice/file_explorer.py)

## Theory and viva questions

<details>
<summary>Does os.path.join() create a folder?</summary>

No. It builds a path. Use `os.mkdir()` to create the folder.

</details>

<details>
<summary>Why do we sort the result of os.listdir()?</summary>

The order can vary. Sorting makes it easier to find a name and compare two listings.

</details>

<details>
<summary>Why does the explorer check the path before calling getsize()?</summary>

We want the size of a file. The size reported for a directory does not tell us the total size of its contents.

</details>

---

[← Main Guard](../24_Main%20Guard/) · [Course index](../README.md#topic-index) · [Local and Global Variables →](../26_Local%20and%20Global%20Variables/)
