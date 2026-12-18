"""Time Delta
HackerRank - Python track (Date and Time)

Users post updates on social media, and readers see how long ago the post went
up. Posts are published and read in different time zones, so you are given two
timestamps in this format:

    Day dd Mon yyyy hh:mm:ss +xxxx

Here +xxxx is the time zone. Print the absolute difference between the two
timestamps, in seconds.

Input Format:

    The first line holds t, the number of test cases. Each test case is two
    lines, the two timestamps.

Constraints: the input holds only valid timestamps.

Output Format:

    Print the absolute difference in seconds, one line per test case.

Sample Input:

    2
    Sun 10 May 2015 13:54:36 -0700
    Sun 10 May 2015 13:54:36 -0000
    Sat 02 May 2015 19:54:36 +0530
    Fri 01 May 2015 13:54:36 -0000

Sample Output:

    25200
    88200

Approach: let datetime parse the format once with %z, which turns the offset
into an aware datetime, so subtracting the two gives the real difference
whatever the zones are. The absolute value of total_seconds() is the answer,
and it is printed as an integer because every timestamp is whole seconds.
"""

import sys
from datetime import datetime
from typing import List

TIMESTAMP_FORMAT = "%a %d %b %Y %H:%M:%S %z"


def time_delta(first: str, second: str) -> int:
    start = datetime.strptime(first, TIMESTAMP_FORMAT)
    end = datetime.strptime(second, TIMESTAMP_FORMAT)
    return abs(int((start - end).total_seconds()))


def main() -> None:
    lines: List[str] = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    if not lines:
        return

    cases = int(lines[0])
    answers: List[str] = []
    for index in range(cases):
        first = lines[1 + 2 * index]
        second = lines[2 + 2 * index]
        answers.append(str(time_delta(first, second)))

    sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
