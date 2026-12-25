from fractions import Fraction

# Urns X (4R/3B), Y (5R/4B), Z (4R/4B); one ball from each.
# P(exactly 2 red and 1 black), summing the three cases for the black ball.
x_red, x_black = Fraction(4, 7), Fraction(3, 7)
y_red, y_black = Fraction(5, 9), Fraction(4, 9)
z_red, z_black = Fraction(4, 8), Fraction(4, 8)
p = (
    x_black * y_red * z_red
    + x_red * y_black * z_red
    + x_red * y_red * z_black
)
print(f"{p.numerator}/{p.denominator}")
