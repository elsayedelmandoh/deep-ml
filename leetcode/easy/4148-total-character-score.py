class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        return sum(min(word.count(char), limit) for char, limit in zip(chars, limits))
