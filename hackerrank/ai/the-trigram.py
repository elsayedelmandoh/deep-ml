"""The Trigram (HackerRank AI domain, Natural Language Processing).

Given a paragraph (a chunk of text under 10 kilobytes), print the most
frequent trigram (three consecutive words in the same sentence), lowercase;
ties go to the trigram that occurs first in the text.

Approach: read all of stdin, split into sentences on . ! ?, extract words
per sentence so trigrams never cross a sentence boundary, count them while
remembering first occurrence order, then pick the highest count with the
earliest first occurrence.
"""

import re
import sys
from collections import Counter

if __name__ == "__main__":
    text = sys.stdin.read().lower()
    sentences = re.split(r"[.!?]+", text)
    trigrams = []
    for sentence in sentences:
        words = re.findall(r"[a-z]+(?:'[a-z]+)?", sentence)
        trigrams.extend(tuple(words[i:i + 3]) for i in range(len(words) - 2))
    counts = Counter(trigrams)
    first = {}
    for idx, t in enumerate(trigrams):
        first.setdefault(t, idx)
    best = max(trigrams, key=lambda t: (counts[t], -first[t]))
    print(" ".join(best))
