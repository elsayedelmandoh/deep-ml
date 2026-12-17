"""Power - Mod Power
HackerRank - Math

Given three integers a, b and m, print a to the power b and then a to the power b
modulo m.

Approach: pow(a, b) for the power and pow(a, b, m) for the modular power, which the
three-argument form computes directly.
"""

a = int(input())
b = int(input())
m = int(input())
print(pow(a, b))
print(pow(a, b, m))
