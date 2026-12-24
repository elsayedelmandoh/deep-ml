def estimate(ratings, asked_chances, wanted_chances):
    return sum(
        r * wanted / asked
        for r, asked, wanted in zip(ratings, asked_chances, wanted_chances)
    ) / len(ratings)
