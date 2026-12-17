"""1556. Thousand Separator
LeetCode - Easy

Given an integer n, add a dot (".") as the thousands separator and return it in
string format.

Example: 987 returns "987" and 1234 returns "1.234".

Approach: peel three digits off the right of the number as a string, collect the
groups, and join them with dots from the left.

This stands in for the commas-and-underscore exercise: that one put commas
between groups and an underscore before the last three digits, while the judge
puts a dot between every group.
"""


class Solution:
    def thousandSeparator(self, n: int) -> str:
        digits = str(n)
        groups = []
        while len(digits) > 3:
            groups.append(digits[-3:])
            digits = digits[:-3]
        groups.append(digits)
        return ".".join(reversed(groups))
