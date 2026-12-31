"""Check the lessons.

python scripts/check_lessons.py lint   the format: one title, clean lines, closed code blocks
python scripts/check_lessons.py test   the content: all parts are there, all file links work
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = sorted((ROOT / "lessons").glob("*.md"))
PARTS = ["In one picture", "What", "Why", "How", "Example", "Common problems", "Interview answer"]


def without_code(text):
    """Remove code blocks, because # and [] mean something else there."""
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def lint(path, text):
    errors = []
    titles = re.findall(r"^# .+", without_code(text), flags=re.M)
    if len(titles) != 1:
        errors.append(f"needs exactly 1 title, found {len(titles)}")
    if len(re.findall(r"^```", text, flags=re.M)) % 2:
        errors.append("a code block is not closed")
    for number, line in enumerate(text.splitlines(), start=1):
        if line != line.rstrip():
            errors.append(f"line {number}: extra space at the end")
    return errors


def test(path, text):
    errors = []
    if path in LESSONS and "```mermaid" not in text:
        errors.append("needs a diagram")
    text = without_code(text)
    if path in LESSONS:
        for part in PARTS:
            if not re.search(rf"^## {part}$", text, flags=re.M):
                errors.append(f"part is missing: {part}")
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if link.startswith(("http://", "https://", "#")):
            continue
        if not (path.parent / link.split("#")[0]).exists():
            errors.append(f"broken link: {link}")
    if path.name == "README.md":
        for lesson in LESSONS:
            if f"(lessons/{lesson.name})" not in text:
                errors.append(f"lesson is not in the list: {lesson.name}")
    return errors


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("lint", "test"):
        sys.exit("Use: python scripts/check_lessons.py lint|test")
    check = {"lint": lint, "test": test}[sys.argv[1]]
    failed = 0
    for path in [ROOT / "README.md", *LESSONS]:
        errors = check(path, path.read_text(encoding="utf-8"))
        name = path.relative_to(ROOT).as_posix()
        print(f"{'FAIL' if errors else 'ok  '}  {name}")
        for error in errors:
            print(f"      {error}")
        failed += bool(errors)
    if failed:
        sys.exit(f"{failed} file(s) need a fix")
    print("All good")


if __name__ == "__main__":
    main()
