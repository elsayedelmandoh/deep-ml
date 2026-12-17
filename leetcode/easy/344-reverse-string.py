"""344. Reverse String
LeetCode - Easy

The input is a string given as an array of characters s. Reverse it in place,
with O(1) extra memory.

Approach: call reverse() on the list, which turns it around in place without
building a second array.
"""

from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        s.reverse()
