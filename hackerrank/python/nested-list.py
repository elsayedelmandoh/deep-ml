"""Nested Lists
HackerRank - Basic Data Types

Given each student's name and grade, print the name, or the names, of the
students with the second lowest grade, in alphabetical order.

Approach: collect the grades into a set, sort it and take the second lowest, then print the
names that hold that grade, sorted.
"""

records = []
for _ in range(int(input())):
    name = input()
    score = float(input())
    records.append([name,score])
second_highest = sorted(set([score for name, score in records]))[1]
print('\n'.join(sorted([name for name, score in records if score == second_highest])))
