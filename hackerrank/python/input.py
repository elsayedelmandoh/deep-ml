"""Input()
HackerRank - Built-Ins

The first line holds two integers, and the second holds an expression using the
numbers on the first line. Evaluate the expression and print whether it equals the
second integer.

Approach: split the first line into its numbers, evaluate the expression with eval, and
compare the result with the second number.
"""

a = input().split()
x = int(a[0])
print(eval(input()) == int(a[1]))
