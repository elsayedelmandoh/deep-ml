"""Time Conversion
HackerRank - Warmup

Given a time in 12-hour AM/PM format, return the same time in 24-hour form, so
12:00:00AM becomes 00:00:00 and 12:00:00PM stays 12:00:00.

Approach: read the hour, the rest of the time and the suffix. For AM the hour becomes 0
when it is 12; for PM the hour gains 12 unless it is already 12.
"""

import sys

def main():
    s = sys.stdin.read().strip()
    h = int(s[0:2])
    rest = s[2:8]
    ap = s[8:10]
    if ap == 'AM':
        if h == 12:
            h = 0
    else:
        if h != 12:
            h += 12
    print('%02d%s' % (h, rest))

main()
