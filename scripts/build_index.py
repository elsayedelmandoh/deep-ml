#!/usr/bin/env python3
"""Regenerate INDEX.md from the solution files on disk.

Run it from anywhere:

    python3 scripts/build_index.py

It reads the folders below, sorts every solution, and writes INDEX.md.
The prose lives here too, so edit this file when a section needs to change,
not the generated README. Standard library only.
"""

import json
import os
import re
import textwrap
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Solved counts as the three platforms report them. The files cannot tell you
# this: a problem can be solved on the platform and stored here in two
# languages, or not stored yet.
#
# They are read from the ledger the profile repository publishes, which reads LeetCode,
# HackerRank and Deep-ML once per run and feeds the site hero and the profile
# card from the same numbers. Following it here is what keeps the index, the
# site and the profile from disagreeing. If the ledger cannot be read, the last
# numbers below are kept and the run says so; they are never guessed.
LEDGER_URL = ("https://raw.githubusercontent.com/elsayedelmandoh/"
              "elsayedelmandoh/main/data/ledger.json")
LAST_KNOWN = {"leetcode": 128, "hackerrank": 114, "deep_ml": 49}


def platform_counts():
    local = os.environ.get("LEDGER_PATH")
    try:
        if local:
            problems = json.loads(Path(local).read_text(encoding="utf-8"))["problems"]
        else:
            with urllib.request.urlopen(LEDGER_URL, timeout=25) as r:
                problems = json.loads(r.read().decode("utf-8"))["problems"]
        return {"leetcode": int(problems["leetcode"]),
                "hackerrank": int(problems["hackerrank"]),
                "deep_ml": int(problems["deepml"])}
    except Exception as exc:  # noqa: BLE001
        print(f"ledger unreadable ({exc}); keeping the last known counts {LAST_KNOWN}")
        return dict(LAST_KNOWN)


PLATFORM = platform_counts()

# Deep-ML problems that are solved on the platform but whose code is not in this
# repository yet. Read from the platform's own solved list on the date below.
# Nothing here is counted anywhere: a problem enters the tables and the totals
# only when its solution file exists under problems/, labs/, math/ or
# intuition/. Keep the list current when the platform moves.
PENDING_DEEP_ML = []
PENDING_READ_ON = "2026-12-31"

LEETCODE_DIFFICULTIES = ["easy", "medium", "hard"]
HACKERANK_TRACKS = [
    ("python", "python", "Python track"),
    ("problem-solving/python", "problem-solving-python", "Problem Solving in Python"),
    ("problem-solving/cpp", "problem-solving-cpp", "Problem Solving in C++"),
    ("ai", "ai", "AI (Python)"),
]

DEEP_ML = "deep-ml"

ROMAN = {"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"}

SMALL_WORDS = {
    "a", "an", "the", "of", "in", "to", "and", "for", "with", "at", "by",
    "on", "from", "between", "than", "or", "as",
}

NUMBERED = re.compile(r"^(\d+)-(.+)$")
CONTEST_DIR = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.+)$")
SOLUTION_SUFFIXES = (".py", ".cpp", ".java", ".ts", ".js")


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


def leetcode_difficulty(path):
    """Read the difficulty out of a solution's docstring header, if it is there."""
    try:
        head = path.read_text(encoding="utf-8", errors="ignore")[:400]
    except OSError:
        return ""
    match = re.search(r"LeetCode\s*-\s*(Easy|Medium|Hard)", head, re.IGNORECASE)
    return match.group(1) if match else ""


def contest_rows():
    """Contest folders under leetcode/contests/, newest first."""
    folder = ROOT / "leetcode" / "contests"
    if not folder.is_dir():
        return []
    contests = []
    for directory in sorted(
        (p for p in folder.iterdir() if p.is_dir()),
        key=lambda p: p.name,
        reverse=True,
    ):
        files = sorted(
            (p for p in directory.iterdir() if p.is_file() and p.suffix in SOLUTION_SUFFIXES),
            key=lambda p: (
                int(NUMBERED.match(p.stem).group(1)) if NUMBERED.match(p.stem) else float("inf"),
                p.stem.lower(),
            ),
        )
        if not files:
            continue
        match = CONTEST_DIR.match(directory.name)
        date = match.group(1) if match else ""
        title = humanise(match.group(2) if match else directory.name)
        entries = []
        for path in files:
            numbered = NUMBERED.match(path.stem)
            number = numbered.group(1) if numbered else ""
            problem = humanise(numbered.group(2) if numbered else path.stem)
            entries.append((number, problem, leetcode_difficulty(path), path))
        contests.append((directory, date, title, entries))
    return contests


def hackerank_rows():
    rows = []
    for relative_dir, key, heading in HACKERANK_TRACKS:
        suffix = ".cpp" if relative_dir.endswith("cpp") else ".py"
        entries = [(humanise(p.stem), p) for p in collect(f"hackerrank/{relative_dir}", suffix)]
        entries.sort(key=lambda e: e[0].lower())
        rows.append((relative_dir, key, heading, entries))
    return rows


def deep_ml_rows(folder_name, suffix):
    folder = ROOT / folder_name
    if not folder.is_dir():
        return []
    entries = []
    for path in sorted(folder.glob(f"*/{suffix}")):
        slug = re.sub(r"^[0-9a-f]{8}-[0-9a-f-]{27}-", "", path.parent.name)
        slug = re.sub(r"^\d+-", "", slug)
        entries.append((humanise(slug), path))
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
    contests = contest_rows()
    deep = deep_ml_rows("problems", "solution.py")
    labs = deep_ml_rows("labs", "solution.py")
    math_rows = deep_ml_rows("math", "README.md")
    intuition_rows = deep_ml_rows("intuition", "solution.py")

    lc_total = sum(len(entries) for _, entries in lc)
    lc_counts = {difficulty: len(entries) for difficulty, entries in lc}
    hr_counts = {key: len(entries) for _, key, _, entries in hr}
    hr_python = hr_counts["python"] + hr_counts["problem-solving-python"] + hr_counts["ai"]
    hr_cpp = hr_counts["problem-solving-cpp"]
    hr_total = hr_python + hr_cpp
    contest_total = sum(len(entries) for _, _, _, entries in contests)
    deep_total = len(deep)
    labs_total = len(labs)
    math_total = len(math_rows)
    intuition_total = len(intuition_rows)
    deep_word = "problem" if deep_total == 1 else "problems"
    lab_word = "lab" if labs_total == 1 else "labs"
    math_word = "math problem" if math_total == 1 else "math problems"
    intuition_word = ("intuition problem" if intuition_total == 1
                      else "intuition problems")
    contest_word = "solution" if contest_total == 1 else "solutions"
    contest_holder = "contest" if len(contests) == 1 else "contests"

    unnumbered = [p for _, entries in lc for number, _, p in entries if not number]

    toc = [
        ("What this repository is", 2),
        ("How it is organised", 2),
        ("Getting started", 2),
        (f"LeetCode solutions ({lc_total})", 2, "LeetCode solutions"),
    ]
    if contests:
        toc.append((f"Contests ({contest_total})", 3))
    toc.extend([
        (f"Easy ({lc_counts['easy']})", 3),
        (f"Medium ({lc_counts['medium']})", 3),
        (f"Hard ({lc_counts['hard']})", 3),
        (f"HackerRank solutions ({hr_total} files)", 2, "HackerRank solutions"),
        (f"Python track ({hr_counts['python']})", 3),
        (f"Problem Solving in Python ({hr_counts['problem-solving-python']})", 3),
        (f"Problem Solving in C++ ({hr_counts['problem-solving-cpp']})", 3),
        (f"AI ({hr_counts['ai']})", 3),
        (f"Deep-ML solutions ({PLATFORM['deep_ml']})", 2, "Deep-ML solutions"),
        (f"Problems ({deep_total})", 3),
        (f"Labs ({labs_total})", 3),
        (f"Math ({math_total})", 3),
        (f"Intuition ({intuition_total})", 3),
        ("Regenerating this index", 2),
        ("Contributing", 2),
        ("Author", 2),
    ])
    toc_lines = []
    for entry in toc:
        text, level = entry[0], entry[1]
        target = entry[2] if len(entry) > 2 else text
        toc_lines.append(("- " if level == 2 else "  - ") + f"[{text}](#{anchor(target)})")

    platform_total = sum(PLATFORM.values())
    intro = textwrap.fill(
        "My solutions to LeetCode, HackerRank and Deep-ML problems. The three platforms "
        f"count {PLATFORM['leetcode']} LeetCode, {PLATFORM['hackerrank']} HackerRank and "
        f"{PLATFORM['deep_ml']} Deep-ML problems solved, {platform_total} in all; the tables "
        "below list what is in this repository: "
        f"{lc_total} LeetCode solutions plus {contest_total} contest {contest_word}, "
        f"{hr_total} HackerRank files and {deep_total} Deep-ML {deep_word} plus {labs_total} "
        f"{lab_word}, {math_total} {math_word} and {intuition_total} {intuition_word}. "
        "Each file is one complete solution.",
        width=80,
    )

    contests_block = ""
    if contests:
        contests_intro = textwrap.fill(
            f"{contest_total} {contest_word} from {len(contests)} LeetCode {contest_holder}, "
            "one folder per contest under `leetcode/contests/`, newest first. A row is a "
            "solution that was accepted while the contest was running.",
            width=80,
        )
        blocks = [f"### Contests ({contest_total})", contests_intro]
        for _, date, title, entries in contests:
            label = f"**{title}{f' - {date}' if date else ''}**"
            rows = [
                (number or "-", problem, difficulty or "-", link(path))
                for number, problem, difficulty, path in entries
            ]
            blocks.append(label)
            blocks.append(table(['#', 'Problem', 'Difficulty', 'Solution'], rows))
        contests_block = "\n" + "\n\n".join(blocks) + "\n"

    contests_tree = (
        f"{len(contests)} contest {'folder' if len(contests) == 1 else 'folders'}, "
        f"{contest_total} files, newest first"
        if contests else "empty until the first contest lands"
    )

    parts = []
    parts.append(f"""# Problem Solving in Python

{intro}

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

The LeetCode contest solutions are the same thing under time pressure: one folder
per contest, holding the solutions I had accepted when the contest closed.

The point of the repository is practice and reference: a clear, commented
solution for each problem, easy to read later and easy to compare against a
different approach.

## How it is organised

```text
leetcode/
  easy/                  {lc_counts['easy']} files
  medium/                {lc_counts['medium']} files
  hard/                  {lc_counts['hard']} files
  contests/              {contests_tree}
hackerrank/
  python/                {hr_counts['python']} files, HackerRank Python track
  problem-solving/
    python/              {hr_counts['problem-solving-python']} files, algorithm problems in Python
    cpp/                 {hr_counts['problem-solving-cpp']} files, algorithm problems in C++
  ai/                    {hr_counts['ai']} files, AI track
problems/              platform-managed Deep-ML folders, one per problem
labs/                  platform-managed Deep-ML labs
math/                  platform-managed Deep-ML math problems
intuition/             platform-managed Deep-ML intuition problems
scripts/
  build_index.py         regenerates INDEX.md
```

- `leetcode/` is split by difficulty. A solution goes in `leetcode/easy/`,
  `leetcode/medium/` or `leetcode/hard/` to match the difficulty LeetCode lists,
  and the file is named `<number>-<kebab-slug>.py`, for example
  `1482-minimum-number-of-days-to-make-m-bouquets.py`.
- `leetcode/contests/` holds contest work, one folder per contest named
  `<yyyy-mm-dd>-<contest-slug>`, for example
  `leetcode/contests/2026-12-19-biweekly-contest-198/`. The date prefix sorts the
  folders newest first on disk and in the index. Inside a contest folder the files
  use the same `<number>-<kebab-slug>.py` name, where the number is the problem's
  position in that contest.
- `hackerrank/` is split by track. A Python solution goes in `hackerrank/python/`
  when it comes from the Python track, in `hackerrank/problem-solving/python/`
  when it is an algorithm problem, and in `hackerrank/ai/` when it comes from the
  AI track, named `<kebab-slug>.py`. The older C++ ones are the same kind of
  algorithm problem in `hackerrank/problem-solving/cpp/`, named `<kebab-slug>.cpp`,
  kept apart from the Python solutions.
- `problems/`, `labs/`, `math/` and `intuition/` are written by Deep-ML itself:
  one folder per solved item, each with its own `solution.py` and problem
  `README.md`. Nothing else in the repository should write there.
- The `one-week-preparation-kit-*` files are HackerRank's 1 Week Preparation Kit
  problems and sit with the other algorithm problems.
- There are no SQL solutions yet, so there is no `hackerrank/sql/` folder.
- The same rules hold for every file. One problem per file, never two. The
  explanation goes in the module docstring at the top, with the statement, the
  approach and the reasoning, so a file makes sense without the problem page
  open. Annotations come from `typing`, so `List` is imported at the top of the
  file instead of being written as `list`.
- `INDEX.md` is generated by `scripts/build_index.py` and never edited by
  hand. Add, rename or delete a solution and run the script; the section below
  has the command. `README.md` is not ours: Deep-ML regenerates it on every
  push, so it is left alone.

## Getting started

```bash
git clone https://github.com/elsayedelmandoh/deep-ml.git
cd deep-ml
```

Open any file directly, or run one of the HackerRank scripts:

```bash
python3 hackerrank/python/py-hello-world.py
```

## LeetCode solutions

{lc_total} solutions, split by the difficulty LeetCode lists for each problem.
{contests_block}""")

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

    # A problem solved in two languages is still one problem: the platform counts
    # distinct challenges, so the count here is distinct slugs, never file count.
    hr_slugs = {}
    for _, _, _, entries in hr:
        for _, path in entries:
            hr_slugs.setdefault(path.stem, []).append(path)
    hr_distinct = len(hr_slugs)
    hr_twice = {slug: paths for slug, paths in hr_slugs.items() if len(paths) > 1}
    if hr_twice:
        twice = "; ".join(
            f"{humanise(slug)} is kept twice, in " + " and ".join(sorted(p.suffix.lstrip(".") for p in paths))
            for slug, paths in sorted(hr_twice.items())
        )
        twice_note = f" {twice}: one problem, {sum(len(p) for p in hr_twice.values())} files, counted once."
    else:
        twice_note = ""
    if hr_distinct != PLATFORM["hackerrank"]:
        print(f"note: {hr_distinct} distinct HackerRank slugs in the repository, "
              f"the platform reports {PLATFORM['hackerrank']} solved")

    parts.append(f"""## HackerRank solutions

{hr_total} files, split by the track each problem comes from: {hr_python} Python solutions and {hr_cpp} older C++ ones, covering the {PLATFORM['hackerrank']} problems solved on the platform.{twice_note} The `one-week-preparation-kit-*` files are separate challenges on the platform, not second copies of the problems they resemble.
""")
    for relative_dir, key, heading, entries in hr:
        rows = [(title, link(path)) for title, path in entries]
        parts.append(f"""### {heading} ({len(entries)})

{table(['Problem', 'Solution'], rows)}
""")

    deep_rows = [(title, link(path)) for title, path in deep]
    lab_rows = [(title, link(path)) for title, path in labs]
    math_table_rows = [(title, link(path)) for title, path in math_rows]
    intuition_table_rows = [(title, link(path)) for title, path in intuition_rows]
    deep_items = deep_total + labs_total + math_total + intuition_total
    if deep_items > PLATFORM["deep_ml"]:
        deep_gap = (
            f"the platform counts {PLATFORM['deep_ml']} solved, so the extra folders "
            "are kept as records and not counted."
        )
    elif deep_items < PLATFORM["deep_ml"]:
        missing = PLATFORM["deep_ml"] - deep_items
        deep_gap = (
            f"the platform counts {PLATFORM['deep_ml']} solved, so {missing} "
            f"solved item{'' if missing == 1 else 's'} "
            f"{'is' if missing == 1 else 'are'} not in the repository yet."
        )
        if PENDING_DEEP_ML:
            named = ", ".join(f"{number} ({title})" for number, title in PENDING_DEEP_ML)
            deep_gap += (
                f" As of {PENDING_READ_ON} the missing ones are: {named}. They are "
                "solved on the platform but their code is not here, so they are "
                "not counted in the tables or the totals above."
            )
    else:
        deep_gap = (
            f"the platform counts {PLATFORM['deep_ml']} solved, the same as the "
            "folders here."
        )
    deep_intro = textwrap.fill(
        f"{deep_total} {deep_word}, {labs_total} {lab_word}, {math_total} {math_word} "
        f"and {intuition_total} {intuition_word} from Deep-ML, one folder each under "
        f"`problems/`, `labs/`, `math/` and `intuition/`. That is {deep_items} items on "
        f"disk; {deep_gap}",
        width=80,
    )
    parts.append(f"""## Deep-ML solutions

{deep_intro}
""")
    parts.append(f"""### Problems ({deep_total})

{table(['Problem', 'Solution'], deep_rows)}
""")
    parts.append(f"""### Labs ({labs_total})

{table(['Problem', 'Solution'], lab_rows)}
""")
    parts.append(f"""### Math ({math_total})

{table(['Problem', 'Solution'], math_table_rows)}
""")
    parts.append(f"""### Intuition ({intuition_total})

{table(['Problem', 'Solution'], intuition_table_rows)}
""")

    parts.append("""## Regenerating this index

`INDEX.md` is generated. After adding, removing or renaming a solution, run:

```bash
python3 scripts/build_index.py
```

The script reads the folders on disk, so a new file shows up in the right table as
soon as it sits in the right folder. Titles come from the file names, difficulty
from the `leetcode/` subfolder or the solution's own header, and the track from
the `hackerrank/` subfolder. Only the standard library is used.

## Contributing

Contributions are welcome. If you have a suggestion, an improvement, or another
solution worth adding, open an issue or send a pull request.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
""")

    return "\n".join(parts).rstrip() + "\n", {
        "leetcode": lc_total,
        "contests": contest_total,
        "hackerrank": hr_total,
        "hackerrank_python": hr_python,
        "hackerrank_cpp": hr_cpp,
        "deep_ml": deep_total,
        "labs": labs_total,
        "math": math_total,
        "intuition": intuition_total,
        "counts": lc_counts,
        "tracks": hr_counts,
    }


def main():
    text, stats = build()
    (ROOT / "INDEX.md").write_text(text, encoding="utf-8")
    print(f"leetcode: {stats['leetcode']} files {stats['counts']}")
    print(f"leetcode contests: {stats['contests']} files")
    print(f"hackerrank: {stats['hackerrank']} files {stats['tracks']}")
    print(f"deep-ml: {stats['deep_ml']} problems, {stats['labs']} labs, "
          f"{stats['math']} math, {stats['intuition']} intuition")
    print("wrote INDEX.md")


if __name__ == "__main__":
    main()
