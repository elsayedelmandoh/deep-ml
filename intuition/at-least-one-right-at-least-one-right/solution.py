from math import comb
def pass_at_k(tries, correct, k):
    return 0.0 if k <= 0 or correct <= 0 else 1.0 if tries - correct < k else 1.0 - comb(tries - correct, k) / comb(tries, k)
