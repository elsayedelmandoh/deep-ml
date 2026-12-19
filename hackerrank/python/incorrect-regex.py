"""HackerRank (Python track): Incorrect Regex.

For each of T strings, print True when it is a valid regular expression
and False otherwise. The challenge treats a quantifier directly after
another quantifier (for example ".*+") as the error "multiple repeat";
modern Python would accept that as a possessive quantifier, so that case
is rejected explicitly before compiling. A "?" right after a quantifier
is the lazy modifier and stays valid.
"""

import re

QUANTIFIERS = "*+?"


def has_multiple_repeat(pattern):
    i = 0
    previous_was_quantifier = False
    in_class = False
    while i < len(pattern):
        ch = pattern[i]
        if ch == "\\":
            i += 2
            previous_was_quantifier = False
            continue
        if in_class:
            if ch == "]":
                in_class = False
            i += 1
            continue
        if ch == "[":
            in_class = True
            previous_was_quantifier = False
            i += 1
            continue
        if ch in QUANTIFIERS:
            if previous_was_quantifier and ch != "?":
                return True
            # A lazy "?" after a quantifier does not itself take another
            # quantifier, so keep the flag set after it.
            previous_was_quantifier = True
            i += 1
            continue
        if ch == "{":
            match = re.match(r"\{\d+(,\d*)?\}", pattern[i:])
            if match:
                if previous_was_quantifier:
                    return True
                previous_was_quantifier = True
                i += match.end()
                continue
        previous_was_quantifier = False
        i += 1
    return False


def is_valid_regex(pattern):
    if has_multiple_repeat(pattern):
        return False
    try:
        re.compile(pattern)
        return True
    except re.error:
        return False


def main():
    t = int(input().strip())
    for _ in range(t):
        print(is_valid_regex(input().rstrip("\n")))


if __name__ == "__main__":
    main()
