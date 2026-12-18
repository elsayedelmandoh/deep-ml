"""20. Valid Parentheses
LeetCode - Easy

Given a string holding only the characters (, ), {, }, [ and ], decide whether it
is valid: every opening bracket is closed by the same kind of bracket, in the
right order.

Approach: push opening brackets onto a stack and, when a closing bracket arrives,
check that it matches the top and pop it. The string is valid only when nothing
is left on the stack at the end.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        m = {')': '(', ']': '[', '}': '{'}
        for c in s:
            if c in m:
                if not st or st.pop() != m[c]:
                    return False
            else:
                st.append(c)
        return not st
