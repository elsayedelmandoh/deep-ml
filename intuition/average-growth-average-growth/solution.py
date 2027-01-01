def average_growth(factors):
    product = 1.0
    for factor in factors:
        product *= factor
    return product ** (1 / len(factors))
