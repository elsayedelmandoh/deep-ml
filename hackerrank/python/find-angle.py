"""Find Angle MBC
HackerRank - Python (Math), Medium

Right triangle ABC, right angle at B, M the midpoint of hypotenuse AC.
Given AB and BC, print angle MBC in degrees, rounded to the nearest
integer, followed by the degree symbol.

Approach: the midpoint of the hypotenuse is equidistant from all three
vertices, so triangle MBC is isosceles and angle MBC equals angle MCB,
whose tangent is AB / BC.
"""

import math

ab = float(input())
bc = float(input())
theta = math.degrees(math.atan2(ab, bc))
print(f"{math.floor(theta + 0.5)}\u00b0")
