"""HackerRank (AI domain): Polynomial Regression: Office Prices.

Fit a polynomial regression over the F features to the N training
prices, then predict the price for each of the T test rows. Predictions
within 10% of the actual price are accepted. The polynomial order is set
by the problem setter and not stated, so it is chosen from the data:
degrees 1 to 3 (full monomial expansion) are compared by exact
leave-one-out cross-validation through the hat matrix, preferring the
smaller degree unless a larger one is clearly better. The sample data
is in fact linear, and this selection recovers that instead of
overfitting a cubic to seven rows.
"""

import itertools
import sys

import numpy as np


def expand(rows, degree):
    """All monomials of total degree at most `degree`, constant first."""
    n_features = rows.shape[1]
    columns = [np.ones(len(rows))]
    for total in range(1, degree + 1):
        for combo in itertools.combinations_with_replacement(
            range(n_features), total
        ):
            column = np.ones(len(rows))
            for index in combo:
                column = column * rows[:, index]
            columns.append(column)
    return np.column_stack(columns)


def loo_rmse(design, prices):
    """Exact leave-one-out RMSE for a least-squares fit."""
    # Hat matrix diagonal from the thin SVD: h_ii = sum_j U_ij^2.
    u, _, _ = np.linalg.svd(design, full_matrices=False)
    leverage = np.sum(u ** 2, axis=1)
    if np.any(leverage >= 1.0 - 1e-10):
        return float("inf")
    weights, _, _, _ = np.linalg.lstsq(design, prices, rcond=None)
    residuals = prices - design @ weights
    loo_residuals = residuals / (1.0 - leverage)
    return float(np.sqrt(np.mean(loo_residuals ** 2)))


def main():
    numbers = [float(x) for x in sys.stdin.read().split()]
    if not numbers:
        return
    pos = 0
    n_features = int(numbers[pos])
    n_train = int(numbers[pos + 1])
    pos += 2
    train = np.array(numbers[pos:pos + n_train * (n_features + 1)])
    pos += n_train * (n_features + 1)
    train = train.reshape(n_train, n_features + 1)
    train_rows, train_prices = train[:, :n_features], train[:, n_features]
    n_test = int(numbers[pos])
    pos += 1
    test_rows = np.array(numbers[pos:pos + n_test * n_features]).reshape(
        n_test, n_features
    )

    best_degree, best_score = 1, None
    for degree in (1, 2, 3):
        design = expand(train_rows, degree)
        if design.shape[1] >= n_train:
            continue
        score = loo_rmse(design, train_prices)
        # Prefer the smaller degree unless the larger is >2% better.
        if best_score is None or score < best_score * 0.98:
            best_degree, best_score = degree, score

    design = expand(train_rows, best_degree)
    weights, _, _, _ = np.linalg.lstsq(design, train_prices, rcond=None)
    predictions = expand(test_rows, best_degree) @ weights
    sys.stdout.write("\n".join("{:.3f}".format(p) for p in predictions))


if __name__ == "__main__":
    main()
