from itertools import permutations

s, k = input().split()
for p in sorted(permutations(s, int(k))):
    print(''.join(p))
