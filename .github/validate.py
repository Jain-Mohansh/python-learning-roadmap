"""Check syntax and course links without running student programs."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
errors = []
links = 0
scripts = 0


def lines(path):
    fenced = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced:
            yield number, line


def anchors(path):
    for _, line in lines(path):
        if re.match(r"^#{1,6} ", line):
            yield re.sub(r"[^\w -]", "", line.lower()).strip().replace(" ", "-")


for folder in root.glob("[0-9][0-9]_*"):
    if folder.is_dir() and not (folder / "README.md").is_file():
        errors.append(f"{folder.name}: missing README.md")

for path in root.rglob("*"):
    relative = path.relative_to(root)
    if any(part in {".git", ".venv", "venv", "practice_data"} for part in relative.parts):
        continue
    if not path.is_file():
        continue
    if path.suffix == ".py":
        scripts += 1
        try:
            compile(path.read_bytes(), str(relative), "exec")
        except SyntaxError as error:
            errors.append(f"{relative}:{error.lineno}: {error.msg}")
    if path.suffix != ".md":
        continue
    for number, line in lines(path):
        for raw in re.findall(r'(?:\]\(|(?:src|href)=")([^")]+)', line):
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                continue
            links += 1
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{relative}:{number}: missing target {raw}")
            elif url.fragment:
                if target.is_dir():
                    target = target / "README.md"
                if target.suffix == ".md" and (
                    not target.is_file() or unquote(url.fragment) not in anchors(target)
                ):
                    errors.append(f"{relative}:{number}: missing heading {raw}")

print(f"Checked {scripts} Python files and {links} internal links.")
if errors:
    sys.exit("\n".join(errors))
