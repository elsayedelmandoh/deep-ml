"""The Trigram (HackerRank AI domain, Natural Language Processing).

Given a paragraph, print the most frequent trigram (three consecutive
words), lowercase; ties go to the trigram that occurs first in the text.

Approach: strip punctuation, lowercase, split into words, count trigrams
while remembering first occurrence order, then pick the highest count with
the earliest first occurrence.
"""

import re
from collections import Counter

if __name__ == "__main__":
    s = input()
    words = re.findall(r"[a-z]+", s.lower())
    trigrams = [tuple(words[i:i + 3]) for i in range(len(words) - 2)]
    counts = Counter(trigrams)
    best = max(trigrams, key=lambda t: (counts[t], -trigrams.index(t)))
    print(" ".join(best))
