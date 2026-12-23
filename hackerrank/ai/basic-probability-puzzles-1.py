from fractions import Fraction

favourable = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b <= 9)
print(Fraction(favourable, 36))
