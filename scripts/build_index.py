#!/usr/bin/env python3
"""Regenerate PROBLEMS.md from the problem folders on disk.

Every problem lives in problems/<number>-<slug>/ (Deep-ML and LeetCode) or
problems/<slug>/ (HackerRank), with a README.md and the solution next to it.
Run it from anywhere:

    python3 scripts/build_index.py

The page keeps the shape of the README this repository grew out of: a table of
contents, then the LeetCode tables split by difficulty, the HackerRank tables
split by track, and the Deep-ML table. The untouched original README is kept in
docs/legacy-readme.md.

Standard library only.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
OUTPUT = ROOT / "PROBLEMS.md"

META = re.compile(r"\*\*([^*]+):\*\*\s*([^·\n]+)")
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg"}

LEETCODE_LEVELS = ["Easy", "Medium", "Hard"]
HACKERRANK_TRACKS = ["Python track", "Problem Solving in Python", "Problem Solving in C++"]


def anchor(heading):
    text = heading.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text.strip())


def read_problem(folder):
    readme = folder / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    title = folder.name
    meta = {}
    for line in text.splitlines():
        if line.startswith("# ") and title == folder.name:
            title = line[2:].strip()
        for key, value in META.findall(line):
            meta[key.strip()] = value.strip()
    if "Platform" not in meta and "deep-ml.com" in text:
        # Deep-ML writes these folders itself and marks them in the footer.
        meta["Platform"] = "Deep-ML"
    solution = None
    for suffix in (".py", ".cpp", ".java", ".js"):
        candidate = folder / f"solution{suffix}"
        if candidate.is_file():
            solution = candidate
            break
    images = sorted(p.name for p in folder.iterdir()
                    if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES)
    numbered = re.match(r"^(\d+)-", folder.name)
    return {
        "number": numbered.group(1) if numbered else "-",
        "folder": folder,
        "slug": folder.name.split("-", 1)[1] if "-" in folder.name else folder.name,
        "title": title,
        "meta": meta,
        "solution": solution,
        "images": images,
    }


def table(problems, show_number=True):
    head = ["#"] if show_number else []
    head += ["Problem", "Solution"]
    lines = ["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"]
    for p in problems:
        solution = p["solution"].name if p["solution"] else "solution"
        cells = [str(int(p["number"]))] if show_number else []
        cells += [
            p["title"],
            f"[{solution}]({p['folder'].relative_to(ROOT).as_posix()}/{solution})",
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def build():
    problems = [read_problem(p) for p in sorted(PROBLEMS.iterdir()) if p.is_dir()]
    by_platform = {}
    for p in problems:
        by_platform.setdefault(p["meta"].get("Platform", "Other"), []).append(p)

    deep = by_platform.pop("Deep-ML", [])
    leet = by_platform.pop("LeetCode", [])
    hacker = by_platform.pop("HackerRank", [])
    other = [p for rest in by_platform.values() for p in rest]

    deep.sort(key=lambda p: p["title"])
    leet.sort(key=lambda p: int(p["number"]))
    hacker.sort(key=lambda p: p["title"])

    leet_groups = {}
    for p in leet:
        leet_groups.setdefault(p["meta"].get("Difficulty", "Other").capitalize(), []).append(p)
    leet_order = [name for name in LEETCODE_LEVELS if name in leet_groups]
    leet_order += sorted(name for name in leet_groups if name not in LEETCODE_LEVELS)

    hacker_groups = {}
    for p in hacker:
        hacker_groups.setdefault(p["meta"].get("Track", "Other"), []).append(p)
    hacker_order = [name for name in HACKERRANK_TRACKS if name in hacker_groups]
    hacker_order += sorted(name for name in hacker_groups if name not in HACKERRANK_TRACKS)

    with_images = [p for p in problems if p["images"]]
    total = len(problems)

    toc = ["## Table of Contents", ""]
    for heading in ["What this repository is", "How it is organised", "Getting started"]:
        toc.append(f"- [{heading}](#{anchor(heading)})")
    toc.append(f"- [LeetCode solutions ({len(leet)})](#leetcode-solutions)")
    for name in leet_order:
        toc.append(f"  - [{name} ({len(leet_groups[name])})](#{anchor(name)}-{len(leet_groups[name])})")
    toc.append(f"- [HackerRank solutions ({len(hacker)})](#hackerrank-solutions)")
    for name in hacker_order:
        toc.append(f"  - [{name} ({len(hacker_groups[name])})](#{anchor(name)}-{len(hacker_groups[name])})")
    toc.append(f"- [Deep-ML solutions ({len(deep)})](#deep-ml-solutions)")
    if with_images:
        toc.append("- [Working images](#working-images)")
    for heading in ["Regenerating this index", "Contributing", "Author"]:
        toc.append(f"- [{heading}](#{anchor(heading)})")

    parts = [f"""# Problem Solving

My solutions to LeetCode, HackerRank and Deep-ML problems, one folder per
problem: {total} problems in all ({len(leet)} LeetCode, {len(hacker)} HackerRank
and {len(deep)} Deep-ML).

Each folder under `problems/` holds one problem: a `README.md` with the title,
the platform and the level, and the solution beside it. The Deep-ML folders are
written by Deep-ML itself when I solve a problem there; everything else follows
the same layout, so the repository reads the same way throughout.

Every table below is generated from the folders on disk, so the index always
matches what is in the repository.

""" + "\n".join(toc) + """

## What this repository is

Solutions I wrote while practising data structures, algorithms and machine
learning. The LeetCode and Deep-ML files are Python classes in the usual
`Solution` shape; the HackerRank files read their input from standard input. The
older C++ files are the same kind of HackerRank algorithm problems, written
before I moved to Python, and they stay in the repository as a record of that
work.

The point of the repository is practice and reference: a clear, commented
solution for each problem, easy to read later and easy to compare against a
different approach.

## How it is organised

```text
problems/
  0001-matrix-vector-dot-product/   README.md + solution.py
  0001-two-sum/                     README.md + solution.py
  ...
scripts/
  build_index.py                    regenerates PROBLEMS.md
```

- One folder per problem: `problems/<number>-<slug>/` for Deep-ML and LeetCode,
  and `problems/<slug>/` for HackerRank.
- Deep-ML writes its own folders and keeps its own numbers (`0001`, `0030`,
  `0060`); those folders are never edited by hand.
- A LeetCode folder carries the LeetCode problem number, so
  `problems/0001-two-sum/` is LeetCode 1 and `problems/2751-robot-collisions/`
  is LeetCode 2751. The folder's `README.md` repeats the number under
  **Problem:**.
- HackerRank folders carry no number, because HackerRank has no problem
  numbers: the folder is just the slug, and the track and language are in its
  `README.md`. The one problem that exists in both the Python track and the C++
  track appears twice, as `simple-array-sum` and `simple-array-sum-cpp`.
- The solution file is `solution.py`, or `solution.cpp` for the C++ files.
- Where I saved working images for a problem they sit in the same folder.
- `PROBLEMS.md` is generated by `scripts/build_index.py` and never edited by
  hand. `README.md` is not ours: Deep-ML regenerates it on every push, so it is
  left alone. `docs/legacy-readme.md` is the README this repository grew out of,
  kept exactly as it was.

## Getting started

```bash
git clone https://github.com/elsayedelmandoh/deep-ml.git
cd deep-ml
```

Open any `problems/<number>-<slug>/solution.py` directly, or run one of the
HackerRank scripts:

```bash
python3 problems/0001-two-sum/solution.py
```
"""]

    if leet:
        parts.append(f"""## LeetCode solutions

{len(leet)} solutions, split by the difficulty LeetCode lists for each problem.
""")
        for name in leet_order:
            group = leet_groups[name]
            parts.append(f"""### {name} ({len(group)})

{table(group)}
""")

    if hacker:
        parts.append(f"""## HackerRank solutions

{len(hacker)} solutions, split by the track each problem comes from.
""")
        for name in hacker_order:
            group = hacker_groups[name]
            parts.append(f"""### {name} ({len(group)})

{table(group, show_number=False)}
""")

    if deep:
        parts.append(f"""## Deep-ML solutions

{len(deep)} solutions from [Deep-ML](https://www.deep-ml.com), written there and
pushed here by the site, one file per problem, named after the problem.

{table(deep, show_number=False)}
""")

    if other:
        parts.append(f"""## Other solutions ({len(other)})

{table(other)}
""")

    if with_images:
        listed = ", ".join(f"`{p['number']}`" for p in with_images)
        parts.append(f"""## Working images

{len(with_images)} problem folders also hold the images I saved while working
through the problem: {listed}.
""")

    parts.append("""## Regenerating this index

`PROBLEMS.md` is generated. After adding, removing or renaming a problem folder,
run:

```bash
python3 scripts/build_index.py
```

The script reads the folders on disk and each folder's `README.md`, so a new
problem shows up in the right table as soon as it sits in `problems/`. Only the
standard library is used.

## Contributing

Contributions are welcome. If you have a suggestion, an improvement, or another
solution worth adding, open an issue or send a pull request.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
""")

    OUTPUT.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")
    print(f"problems: {total} (deep-ml {len(deep)}, leetcode {len(leet)}, hackerrank {len(hacker)})")
    for name in leet_order:
        print(f"  leetcode {name}: {len(leet_groups[name])}")
    for name in hacker_order:
        print(f"  hackerrank {name}: {len(hacker_groups[name])}")
    print("wrote PROBLEMS.md")


if __name__ == "__main__":
    build()
