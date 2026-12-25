from fractions import Fraction

# P(first red, then black) = (3/7) * (4/6)
p = Fraction(3, 7) * Fraction(4, 6)
print(f"{p.numerator}/{p.denominator}")
