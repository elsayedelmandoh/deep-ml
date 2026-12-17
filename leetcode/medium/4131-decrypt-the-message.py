"""4131. Decrypt the Message
LeetCode - Medium

The string s holds tokens separated by single spaces. Each token is a word of
lowercase letters followed by '#' and its key. Decrypt by shifting every letter
of the word back by the key, wrapping around the alphabet, and return the words in
order with the keys removed.

Approach: split the message on spaces, split each token at its last '#', and shift
each letter back by the key modulo 26.
"""

class Solution:
    def decryptMessage(self, s: str) -> str:
        out = []
        for tok in s.split():
            word, key = tok.rsplit('#', 1)
            k = int(key) % 26
            out.append(''.join(chr((ord(c) - 97 - k) % 26 + 97) for c in word))
        return ' '.join(out)
