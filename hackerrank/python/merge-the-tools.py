"""Merge the Tools
HackerRank - python track
"""

from collections import OrderedDict

def merge_the_tools(s, k):
    # your code goes here
    n = len(s)
    m = int(n/k)
    res = []
    for i in range(0,n,k):
        res.append("".join(OrderedDict.fromkeys(s[i:i+k])))
    print("\n".join(res))
    
