"""Checks the lessons before they are published: learn.json reads, every lesson it names is
here, every picture a lesson shows is here, and every path is one the Hub accepts (relative,
forward slashes, no '..'). Run: python check.py (exit code 1 on a problem)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IMAGE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)\s*$")


def safe(p: str) -> bool:
    return bool(p) and "\\" not in p and ":" not in p and all(s not in ("", ".", "..") for s in p.split("/"))


def main() -> int:
    problems = []
    course = json.loads((ROOT / "learn.json").read_text(encoding="utf-8"))
    if not course.get("version"):
        problems.append("learn.json: no version (raise it with every publish)")
    written = 0
    for m in course["modules"]:
        for lesson in m["lessons"]:
            f = lesson.get("file")
            if not f:
                continue
            written += 1
            if not safe(f):
                problems.append(f"{f}: not a path the Hub accepts")
                continue
            path = ROOT / f
            if not path.is_file():
                problems.append(f"{f}: missing")
                continue
            for line in path.read_text(encoding="utf-8").splitlines():
                hit = IMAGE.match(line.strip())
                if not hit:
                    continue
                pic = f"{f.rsplit('/', 1)[0]}/{hit.group(1)}" if "/" in f else hit.group(1)
                if not safe(pic):
                    problems.append(f"{f}: picture path {hit.group(1)} is not one the Hub accepts")
                elif not (ROOT / pic).is_file():
                    problems.append(f"{f}: picture {hit.group(1)} is missing")
    for p in problems:
        print(p)
    print(f"{written} lessons, {len(problems)} problems")
    return 1 if problems or written == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
