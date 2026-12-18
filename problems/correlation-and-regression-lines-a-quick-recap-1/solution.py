"""Correlation and Regression Lines - A Quick Recap #1
HackerRank - AI, Statistics and Machine Learning

Given the test scores of 10 students in Physics and History, compute Karl
Pearson's coefficient of correlation between these scores, rounded to three
decimal places.

    Physics Scores  15  12  8   8   7   7   7   6   5   3
    History Scores  10  25  17  11  13  17  20  13  9   15

Output Format:

    Print the correlation coefficient as a floating-point value rounded to
    three decimal places, without leading or trailing spaces.

Approach: Pearson's r is the sum of the products of the paired deviations from
each mean, divided by the square root of the two sums of squared deviations.
The coefficient is symmetric and scale free, so it does not matter which
subject is x and which is y. The program computes r from the scores rather than
printing a remembered number, then formats it to three decimals.
"""

import math
from typing import List

PHYSICS: List[int] = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
HISTORY: List[int] = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]


def pearson_r(xs: List[int], ys: List[int]) -> float:
    count = len(xs)
    mean_x = sum(xs) / count
    mean_y = sum(ys) / count

    covariance = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    variance_x = sum((x - mean_x) ** 2 for x in xs)
    variance_y = sum((y - mean_y) ** 2 for y in ys)

    return covariance / math.sqrt(variance_x * variance_y)


def main() -> None:
    print(f"{pearson_r(PHYSICS, HISTORY):.3f}")


if __name__ == "__main__":
    main()
