class Solution:
    def decryptMessage(self, s: str) -> str:
        out = []
        for tok in s.split():
            word, key = tok.rsplit('#', 1)
            k = int(key) % 26
            out.append(''.join(chr((ord(c) - 97 - k) % 26 + 97) for c in word))
        return ' '.join(out)
