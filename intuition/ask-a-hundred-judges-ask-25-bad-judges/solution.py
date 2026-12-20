import random


def rows_for(judge, n_rows):
    rng = random.Random(10007 + judge)
    return [rng.randrange(n_rows) for _ in range(n_rows)]
