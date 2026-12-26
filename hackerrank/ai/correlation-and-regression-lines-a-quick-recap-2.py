"""Correlation and Regression Lines - A Quick Recap #2
HackerRank - AI (Statistics and Machine Learning), Medium

Given Physics and History scores for ten students, print the slope of
the regression line with Physics as the independent variable, rounded
to three decimal places.

Approach: slope = covariance(x, y) / variance(x), computed directly
from the two score lists.
"""

physics = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
history = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]
mean_x = sum(physics) / len(physics)
mean_y = sum(history) / len(history)
slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(physics, history)) / sum(
    (x - mean_x) ** 2 for x in physics
)
print(f"{slope:.3f}")
