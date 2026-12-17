#!/usr/bin/env python3
"""Regenerate README.md from the solution files on disk.

Run it from anywhere:

    python3 scripts/build_index.py

It reads the folders below, sorts every solution, and writes README.md.
The prose lives here too, so edit this file when a section needs to change,
not the generated README. Standard library only.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LEETCODE_DIFFICULTIES = ["easy", "medium", "hard"]
HACKERANK_TRACKS = [
    ("python", "Python track", "Python track"),
    ("problem-solving/python", "problem-solving-python", "Problem Solving in Python"),
    ("problem-solving/cpp", "problem-solving-cpp", "Problem Solving in C++"),
]

OTHER_PRACTICE = "other-practice"

ROMAN = {"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"}

SMALL_WORDS = {
    "a", "an", "the", "of", "in", "to", "and", "for", "with", "at", "by",
    "on", "from", "between", "than", "or", "as",
}

NUMBERED = re.compile(r"^(\d+)-(.+)$")


def humanise(slug):
    """Turn a file-name slug into a readable title: 3sum -> 3 Sum."""
    words = []
    for word in slug.split("-"):
        if not word:
            continue
        split = re.match(r"^(\d+)([A-Za-z].*)$", word)
        if split:
            words.extend([split.group(1), split.group(2)])
        else:
            words.append(word)
    out = []
    for i, word in enumerate(words):
        if word.lower() in ROMAN and word.isalpha():
            out.append(word.upper())
        elif i == 0 or word.lower() not in SMALL_WORDS:
            out.append(word[0].upper() + word[1:] if word else word)
        else:
            out.append(word.lower())
    return " ".join(out)


def anchor(heading):
    """GitHub anchor for a heading."""
    text = heading.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text.strip())


def collect(relative_dir, suffix):
    folder = ROOT / relative_dir
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.is_file() and p.suffix == suffix)


def leetcode_rows():
    rows = []
    for difficulty in LEETCODE_DIFFICULTIES:
        entries = []
        for path in collect(f"leetcode/{difficulty}", ".py"):
            match = NUMBERED.match(path.stem)
            number = match.group(1) if match else ""
            title = humanise(match.group(2) if match else path.stem)
            entries.append((number, title, path))
        entries.sort(key=lambda e: (int(e[0]) if e[0] else float("inf"), e[1].lower()))
        rows.append((difficulty, entries))
    return rows


def hackerank_rows():
    rows = []
    for relative_dir, key, heading in HACKERANK_TRACKS:
        suffix = ".cpp" if relative_dir.endswith("cpp") else ".py"
        entries = [(humanise(p.stem), p) for p in collect(f"hackerrank/{relative_dir}", suffix)]
        entries.sort(key=lambda e: e[0].lower())
        rows.append((relative_dir, key, heading, entries))
    return rows


def other_practice_rows():
    entries = [(humanise(p.stem), p) for p in collect(OTHER_PRACTICE, ".py")]
    entries.sort(key=lambda e: e[0].lower())
    return entries


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(cells) + " |" for cells in rows)
    return "\n".join(lines)


def link(path):
    return f"[{path.name}]({path.relative_to(ROOT).as_posix()})"


def build():
    lc = leetcode_rows()
    hr = hackerank_rows()
    other = other_practice_rows()

    lc_total = sum(len(entries) for _, entries in lc)
    lc_counts = {difficulty: len(entries) for difficulty, entries in lc}
    hr_counts = {key: len(entries) for _, key, _, entries in hr}
    hr_python = hr_counts["Python track"] + hr_counts["problem-solving-python"]
    hr_cpp = hr_counts["problem-solving-cpp"]
    hr_total = hr_python + hr_cpp

    unnumbered = [p for _, entries in lc for number, _, p in entries if not number]

    toc = [
        ("What this repository is", 2),
        ("How it is organised", 2),
        ("Getting started", 2),
        ("LeetCode solutions", 2),
        (f"Easy ({lc_counts['easy']})", 3),
        (f"Medium ({lc_counts['medium']})", 3),
        (f"Hard ({lc_counts['hard']})", 3),
        ("HackerRank solutions", 2),
        (f"Python track ({hr_counts['Python track']})", 3),
        (f"Problem Solving in Python ({hr_counts['problem-solving-python']})", 3),
        (f"Problem Solving in C++ ({hr_counts['problem-solving-cpp']})", 3),
        (f"Other practice ({len(other)})", 2),
        ("Regenerating this index", 2),
        ("Contributing", 2),
        ("Author", 2),
    ]
    toc_lines = [
        ("- " if level == 2 else "  - ") + f"[{text}](#{anchor(text)})"
        for text, level in toc
    ]

    parts = []
    parts.append(f"""# Problem Solving in Python

My solutions to LeetCode and HackerRank problems: {lc_total} LeetCode problems
in Python, {hr_total} HackerRank problems ({hr_python} in Python and {hr_cpp} older
ones in C++ kept for reference), and {len(other)} short practice problems that do
not come from a judge platform. Each file is one complete solution.

Every table below is generated from the files in this repository, so the index
always matches what is on disk.

## Table of Contents

{chr(10).join(toc_lines)}

## What this repository is

Solutions I wrote while practising data structures and algorithms. The LeetCode
files are Python classes in the usual `Solution` shape; the HackerRank files read
their input from standard input. The older C++ files are the same kind of
HackerRank algorithm problems, written before I moved to Python, and they stay in
the repository as a record of that work.

The `other-practice` files are short exercises that do not come from either
platform, kept with the rest because they are the same kind of practice.

The point of the repository is practice and reference: a clear, commented
solution for each problem, easy to read later and easy to compare against a
different approach.

## How it is organised

```text
leetcode/
  easy/                  {lc_counts['easy']} files
  medium/                {lc_counts['medium']} files
  hard/                  {lc_counts['hard']} files
hackerrank/
  python/                {hr_counts['Python track']} files, HackerRank Python track
  problem-solving/
    python/              {hr_counts['problem-solving-python']} files, algorithm problems in Python
    cpp/                 {hr_counts['problem-solving-cpp']} files, algorithm problems in C++
other-practice/          {len(other)} files, short exercises with no judge platform
scripts/
  build_index.py         regenerates this README
```

- `leetcode/` is split by difficulty. Each file keeps its problem number and
  title in the name, for example `1482-minimum-number-of-days-to-make-m-bouquets.py`.
- `hackerrank/` is split by track. The Python track is the language track; the
  `problem-solving` folders hold the algorithm problems, with the older C++
  solutions kept apart from the Python ones.
- The `one-week-preparation-kit-*` files are HackerRank's 1 Week Preparation Kit
  problems and sit with the other algorithm problems.
- `other-practice/` holds the short exercises that do not come from LeetCode or
  HackerRank, such as the string and number drills. They are named after the
  problem instead of a judge's number.
- There are no SQL solutions yet, so there is no `hackerrank/sql/` folder.

## Getting started

```bash
git clone https://github.com/elsayedelmandoh/problem-solving-python.git
cd problem-solving-python
```

Open any file directly, or run one of the HackerRank scripts:

```bash
python3 hackerrank/python/py-hello-world.py
```

## LeetCode solutions

{lc_total} solutions, split by the difficulty LeetCode lists for each problem.
""")

    for difficulty, entries in lc:
        heading = f"{difficulty.capitalize()} ({len(entries)})"
        rows = [
            (number or "-", title, link(path))
            for number, title, path in entries
        ]
        parts.append(f"""### {heading}

{table(['#', 'Problem', 'Solution'], rows)}
""")

    if unnumbered:
        names = ", ".join(f"`{p.name}`" for p in unnumbered)
        parts.append(f"""{len(unnumbered)} LeetCode files were saved without their problem number in the
name ({names}), so they are listed by title only and sort after the numbered
files in their table.
""")

    parts.append(f"""## HackerRank solutions

{hr_total} solutions, split by the track each problem comes from.
""")
    for relative_dir, key, heading, entries in hr:
        rows = [(title, link(path)) for title, path in entries]
        parts.append(f"""### {heading} ({len(entries)})

{table(['Problem', 'Solution'], rows)}
""")

    other_rows = [(title, link(path)) for title, path in other]
    parts.append(f"""## Other practice ({len(other)})

{len(other)} short exercises that come from general Python practice rather
than a judge platform, so there is no problem number to file them under. They are
named after the problem and grouped here.

{table(['Problem', 'Solution'], other_rows)}
""")

    parts.append("""## Regenerating this index

`README.md` is generated. After adding, removing or renaming a solution, run:

```bash
python3 scripts/build_index.py
```

The script reads the folders on disk, so a new file shows up in the right table as
soon as it sits in the right folder. Titles come from the file names, difficulty
from the `leetcode/` subfolder, and the track from the `hackerrank/` subfolder.
Only the standard library is used.

## Contributing

Contributions are welcome. If you have a suggestion, an improvement, or another
solution worth adding, open an issue or send a pull request.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
""")

    return "\n".join(parts).rstrip() + "\n", {
        "leetcode": lc_total,
        "hackerrank": hr_total,
        "hackerrank_python": hr_python,
        "hackerrank_cpp": hr_cpp,
        "counts": lc_counts,
        "tracks": hr_counts,
    }


def main():
    text, stats = build()
    (ROOT / "README.md").write_text(text, encoding="utf-8")
    print(f"leetcode: {stats['leetcode']} files {stats['counts']}")
    print(f"hackerrank: {stats['hackerrank']} files {stats['tracks']}")
    print("wrote README.md")


if __name__ == "__main__":
    main()
