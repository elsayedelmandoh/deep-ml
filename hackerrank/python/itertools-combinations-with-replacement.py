"""Itertools Combinations with Replacement
HackerRank - python track

'''
take input with split space
EX: hack 22
use function sorted to sort first part in input
Ex: hack
for
'''
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT
from itertools import combinations_with_replacement

st , nb = input().split()

nb = int(nb)

st = list(x for x in st)
st.sort()

ls = list(combinations_with_replacement(st,nb))
ls.sort()
for i in ls:
    st = ''
    for i2 in i:
        st+=i2
    print(st)
