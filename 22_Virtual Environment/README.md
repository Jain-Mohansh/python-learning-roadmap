# 22. Virtual Environment

[← enumerate()](../21_enumerate%28%29/) · [Course index](../README.md#topic-index) · [Import in Python →](../23_Import%20in%20Python/)

[Definition](#definition) · [Quick revision](#quick-revision) · [Practice](#practice-questions) · [Viva](#theory-and-viva-questions)

## Definition

A virtual environment gives a Python project its own set of installed packages. For example, your weather app can use one version of Requests while another project uses a different version.

## What you’ll practise

Install Requests in one environment, check whether a fresh environment can see it and restore the same packages there.

## 1. Create a practice folder

Open a terminal in this topic’s folder. Run the commands in the terminal, outside the Python `>>>` prompt.

```shell
mkdir venv-demo
cd venv-demo
```

## 2. Create and activate your first environment

Choose the commands for your terminal.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS or Linux (Bash or Zsh)**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The `-m` option runs Python’s built-in `venv` module. The last argument, `.venv`, names the folder it creates. Activation makes your terminal use that folder’s Python first.

If Windows cannot find `py`, try `python` instead. If PowerShell blocks activation, open Command Prompt in the same folder and run the Command Prompt activation line.

## 3. Check which Python you’re using

```shell
python --version
python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
```

Look for `.venv` in the interpreter path and `True` on the last line. If you see `False`, check the activation step before installing anything.

## 4. Install and inspect a package

This step requires internet access.

```shell
python -m pip install requests
python -m pip list
python -m pip show requests
```

Find **Version** and **Location** in the output. The location should be inside `.venv`. Using `python -m pip` runs pip with the interpreter you just checked.

## 5. Save the installed versions

Run this inside the new `venv-demo` folder. The command replaces any existing `requirements.txt` in the current folder.

```shell
python -m pip freeze > requirements.txt
deactivate
```

Open `requirements.txt`. You’ll see Requests and the packages it depends on. Deactivating the environment leaves those packages on disk.

## 6. Test isolation and restore the packages

Stay in `venv-demo`. Repeat the two commands from step 2 for your terminal, replacing **every** occurrence of `.venv` with `.venv2`. Then run these checks.

```shell
python -c "import sys; print(sys.executable)"
python -m pip show requests
```

The path should contain `.venv2`. In a fresh environment, pip should report that it cannot find Requests. That warning is the expected result.

Now install the saved versions.

```shell
python -m pip install -r requirements.txt
python -m pip show requests
deactivate
```

Compare the result with step 4. The version should match, and the location should now point into `.venv2`.

## What belongs on GitHub?

Share your code and `requirements.txt`. Keep the environments local. Add these patterns to your project’s `.gitignore` if they aren’t already covered.

```gitignore
.venv/
.venv2/
```

## Common mistakes

> [!WARNING]
> Check the interpreter path before installing packages. A new terminal may use your system Python until you activate the environment again.

## Quick revision

| Command | Purpose |
| --- | --- |
| `python -m venv .venv` | Create an environment using the selected Python interpreter. |
| `python -m pip list` | List packages visible to the current interpreter. |
| `python -m pip freeze` | Print installed versions for a requirements file. |
| `deactivate` | Leave the environment in the current terminal. |

## Practice questions

[Browse the six practice scripts](./Practice/) · [Check your interpreter](./Practice/check_environment.py) · [Explore the environment manager](./Practice/environment_manager.py)

Mark a task complete when you can do it independently.

- [ ] Create a virtual environment using `venv`.
- [ ] Activate the virtual environment.
- [ ] Check the Python version.
- [ ] Install a package.
- [ ] Check installed packages.
- [ ] Generate `requirements.txt`.
- [ ] Install dependencies from `requirements.txt`.
- [ ] Deactivate the environment.
- [ ] Create a separate virtual environment for a project.
- [ ] Understand why virtual environments are useful.

## Theory and viva questions

<details>
<summary>Why give two projects separate environments?</summary>

Each project can install the versions it needs. Upgrading a package in one environment leaves the other project’s installation alone.

</details>

<details>
<summary>Does deactivation delete a package?</summary>

No. The packages stay in the environment directory. Activate it again to use them.

</details>

<details>
<summary>Can you use an environment without activating it?</summary>

Yes. From `venv-demo`, run `.\.venv\Scripts\python.exe -m pip list` on Windows or `./.venv/bin/python -m pip list` on macOS or Linux.

</details>

---

[← enumerate()](../21_enumerate%28%29/) · [Course index](../README.md#topic-index) · [Import in Python →](../23_Import%20in%20Python/)
