"""Designer Door Mat
HackerRank - python track
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT
row , col = map(int,input().split())
pattern = '.|.'
space = '-'
text = 'WELCOME'
for i in range(row//2):
    print((pattern*(2*i+1)).center(col,space))

print(text.center(col,space))

for i in reversed(range(row//2)):
    print((pattern*(2*i+1)).center(col,space))
