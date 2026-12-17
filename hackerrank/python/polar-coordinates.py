"""Polar Coordinates
HackerRank - Math

Given a complex number, print its modulus and then its phase angle.

Approach: build the complex number from the input line and print abs() of it for the
modulus and cmath.phase() for the angle.
"""

import cmath

z = complex(input().strip())
print(abs(z))
print(cmath.phase(z))
