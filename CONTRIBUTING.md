# Contributing to Python Learning Roadmap

If a question confused you, tell me where you got stuck. A clearer explanation, a corrected output or a small test case can help the next student who reads that chapter.

[Course index](./README.md#topic-index) · [Learning roadmap](./ROADMAP.md) · [Open an issue](https://github.com/Jain-Mohansh/python-learning-roadmap/issues/new)

## Report a mistake

Check [existing issues](https://github.com/Jain-Mohansh/python-learning-roadmap/issues) first. If you don’t see the problem there, open an issue and include whatever you know.

- Which chapter and file were you using?
- What did you type or run?
- What did you expect, and what happened instead?
- If Python showed an error, include the message and your Python version. Remove personal details from file paths.

For a confusing explanation, quote the sentence and tell me which part was unclear. You can report it even if you don’t know the answer yet.

## Suggest a change

For a small correction, open the file on GitHub, choose **Edit**, preview your change and follow the prompts to propose a pull request. GitHub may ask you to create a fork, which is your own copy of the repository.

For a new chapter, check the [roadmap](./ROADMAP.md) first. An issue with a short outline helps avoid duplicate work.

### Add a practice question

1. Choose a chapter that already teaches the concepts your solution needs.
2. Follow the folder names in that chapter. Some use `easy`, `medium` and `Challenge`. Others use `Practice`.
3. Start the Python file with a short comment describing the task. Use descriptive names and four spaces for indentation.
4. Link the question from the chapter README under **Practice questions**. Keep independent exercises labelled so learners know when to try one without a solution.
5. Include an example input and expected output when the program asks for input.

Here’s an existing example from [Chapter 26](./26_Local%20and%20Global%20Variables/). The link is relative to that chapter’s README.

```markdown
- [ ] [Create a local variable with the same name as a global variable](./Practice/same_name.py)
```

For a lesson, start with a definition. Show a small example, explain the output, then include common mistakes, quick revision, practice questions and viva questions. Use a nearby chapter as your template.

## Test your changes

Use Python 3.10 or newer. Run the file you changed from the repository’s main folder. For example, try [same_name.py](./26_Local%20and%20Global%20Variables/Practice/same_name.py).

**Windows**

```powershell
py "26_Local and Global Variables/Practice/same_name.py"
```

**macOS or Linux**

```bash
python3 "26_Local and Global Variables/Practice/same_name.py"
```

**Expected output**

```text
Inside: 6
Outside: 40
```

Change the local score to 10. The first line should change and the second should still show 40. Try a similar check for your own solution. For exercises that rename or delete files, use temporary folders and sample files.

## Open a pull request with Git

Fork the repository on GitHub. Replace `YOUR-USERNAME` with your GitHub username before running these commands.

```bash
git clone https://github.com/YOUR-USERNAME/python-learning-roadmap.git
cd python-learning-roadmap
git switch -c docs/clarify-local-score
```

Edit and test your change. The example below assumes you edited the Chapter 26 README. Use your own file path and commit message.

```bash
git status
git add "26_Local and Global Variables/README.md"
git diff --cached
git commit -m "docs: explain why the outside score stays at 40"
git push -u origin docs/clarify-local-score
```

On GitHub, open a pull request from your branch to `Jain-Mohansh/python-learning-roadmap` on `main`. Explain what changed, why it helps and how you checked it.

### Before submitting

- [ ] I reviewed the changes and removed unrelated edits, private information and generated files.
- [ ] I ran any examples I changed and checked their output.
- [ ] I previewed the Markdown and opened the links I added.
- [ ] I updated any affected chapter links, roadmap entries or file counts.

Please share only work you have permission to contribute under the repository’s [MIT License](./LICENSE).
