"""3561. Resulting String After Adjacent Removals
LeetCode - Medium

Repeatedly remove the leftmost pair of adjacent characters that are consecutive
in the alphabet, in either order, treating the alphabet as circular so that a and
z count as consecutive. Return the string once no such pair is left.

Approach: a stack. Each new character is compared with the top of the stack, and
when the two are consecutive the top is popped instead of pushed, which resolves
the cascading removals in one pass.
"""

class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st:
                d = abs(ord(ch) - ord(st[-1]))
                if d == 1 or d == 25:
                    st.pop()
                    continue
            st.append(ch)
        return ''.join(st)
