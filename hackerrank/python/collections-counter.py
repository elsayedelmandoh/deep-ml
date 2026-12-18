"""Collections Counter
HackerRank - python track
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
num_shoes , size_shoes = int(input()) , Counter([int(x) for x in input().split()])

total_money = 0
for _ in range(int(input())):
    size, price = list(map(int,input().split()))
    
    if size_shoes.get(size) and size_shoes.get(size)!=0:
        total_money += price
        size_shoes[size] = size_shoes.get(size) - 1

print(total_money)
