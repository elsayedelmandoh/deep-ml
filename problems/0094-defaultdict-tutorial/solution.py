"""Defaultdict Tutorial
HackerRank - python track
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import defaultdict

n , m = list(map(int,input().split()))
dict_a = defaultdict(list) # 'a', 'a', 'b', 'a', 'b'
for i in range(1,n+1): # 1 2 3 4 5
    dict_a[input()].append(i) 

list_b = [input() for i in range(m)] # 'a' , 'b'

for i in list_b:
    print(*dict_a[i]) if i in dict_a else print(-1)
