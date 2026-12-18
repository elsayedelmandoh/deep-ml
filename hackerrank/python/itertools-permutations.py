"""itertools.permutations()
HackerRank - Itertools

Given a string and an integer k, print every permutation of length k of the
string's characters, in lexicographic order, one per line.

Approach: itertools.permutations with the length, sorted, and each tuple joined back into a
string.
"""

from itertools import permutations

s, k = input().split()
for p in sorted(permutations(s, int(k))):
    print(''.join(p))
