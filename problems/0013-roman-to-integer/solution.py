"""13. Roman to Integer
LeetCode - Easy

Roman numerals are written with the seven symbols I, V, X, L, C, D and M, and a
Roman numeral is converted to an integer by adding the symbol values.

Approach: walk the symbols left to right and add each value, except where a
smaller symbol stands in front of a larger one, which is subtracted instead.
That covers the subtractive pairs such as IV and IX without a separate table.
"""

class Solution:
    def romanToInt(self, s: str) -> int:
        val = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = 0
        for i, c in enumerate(s):
            if i + 1 < len(s) and val[c] < val[s[i + 1]]:
                total -= val[c]
            else:
                total += val[c]
        return total
