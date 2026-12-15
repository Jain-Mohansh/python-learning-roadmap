# 22. Virtual Environment

A virtual environment gives a Python project its own set of installed packages. For example, your weather app can use one version of Requests while another project uses a different version.

**Your task** — Install Requests in one environment, prove that a second environment cannot see it, then recreate the first environment’s package setup.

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

## Practice checklist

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
