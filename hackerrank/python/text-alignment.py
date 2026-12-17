"""Text Alignment
HackerRank - python track

You are given a partial code that is used for generating the HackerRank Logo of variable thickness.

Your task is to replace the blank (______) with rjust, ljust or center.
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT
ip = int(input())
ch = 'H'

# Top cone ..
'''
    H    . 4 space - 1 H - 4 space
   HHH   . 3 space - 3 H - 3 space
  HHHHH  . 2 space - 5 H - 2 space
 HHHHHHH . 1 space - 7 H - 1 space
HHHHHHHHH. 0 space - 9 H - 0 space
'''
for i in range(ip):
  print((ch*i).rjust(ip-1) + ch + (ch*i).ljust(ip-1))

# Top pillars ..
'''
2 space - 5 H - 3 space + 12 space - 5 H - 13 space
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
'''
for i in range(ip+1):
  print((ch*ip).center(ip*2)+(ch*ip).center(ip*6))

# Middle Belt ..
'''
2 space - 25 H - 3 space
  HHHHHHHHHHHHHHHHHHHHHHHHH   .
  HHHHHHHHHHHHHHHHHHHHHHHHH   .
  HHHHHHHHHHHHHHHHHHHHHHHHH   .
'''
for i in range(ip//2+1):
  print((ch*5*ip).center(ip*6))

# Buttom pillars ..
'''
2 space - 5 H - 3 space + 12 space - 5 H - 13 space
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
  HHHHH               HHHHH             .
'''
for i in range(ip+1):
  print((ch*ip).center(ip*2)+(ch*ip).center(ip*6))

# Buttom cone ..
'''
                    HHHHHHHHH . 20 space - 9 H - 1 space
                     HHHHHHH  . 21 space - 7 H - 2 space
                      HHHHH   . 22 space - 5 H - 3 space
                       HHH    . 23 space - 3 H - 4 space
                        H     . 24 space - 1 H - 5 space
'''
for i in range(ip-1,-1,-1): # 4,3,2,1,0
  print(((ch*i).rjust(ip)+ ch +(ch*i).ljust(ip)).rjust(ip*6))
