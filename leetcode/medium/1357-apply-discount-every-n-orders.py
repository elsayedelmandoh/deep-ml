"""LeetCode 1357: Apply Discount Every n Orders (Medium).

Keep a price map and a customer counter. Every n-th bill gets the discount.
"""

from typing import List


class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        bill = 0
        for p, a in zip(product, amount):
            bill += self.price[p] * a
        if self.count % self.n == 0:
            bill = bill * (100 - self.discount) / 100
        return float(bill)
