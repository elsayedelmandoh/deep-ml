"""Correlation and Regression Lines - A Quick Recap #2
HackerRank - AI (Statistics and Machine Learning), Medium

Correlation between Physics (X) and History (Y) scores is 0.8; both
means are 70 and the standard deviations are 12 (Physics) and 15
(History). Print the regression line of Y on X as Y=a+bX with a and b
rounded to two decimal places and no spaces.

Approach: b = r * sd_y / sd_x = 0.8 * 15 / 12 = 1.00 and
a = mean_y - b * mean_x = 70 - 70 = 0.00.
"""

r = 0.8
mean_x = mean_y = 70
sd_x, sd_y = 12, 15
b = r * sd_y / sd_x
a = mean_y - b * mean_x
print(f"Y={a:.2f}+{b:.2f}X")
