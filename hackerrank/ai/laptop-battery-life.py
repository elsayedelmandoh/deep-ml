"""HackerRank (AI domain): Laptop Battery Life.

The training data is linear up to the cap: battery life is twice the
charge time, and the battery never lasts more than 8 hours, so any
charge of 4 hours or more predicts the full 8.00 hours.
"""


def main():
    charge = float(input().strip())
    life = 8.0 if charge >= 4 else 2 * charge
    print(f"{life:.2f}")


if __name__ == "__main__":
    main()
