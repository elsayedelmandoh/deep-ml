def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    if not vectors:
        return []
    n = len(vectors[0])
    means = [sum(vector) / n for vector in vectors]
    result = []
    for i, first in enumerate(vectors):
        row = []
        for j, second in enumerate(vectors):
            covariance = (sum((first[t] - means[i]) * (second[t] - means[j]) for t in range(n)) / (n - 1))
            row.append(round(covariance, 4))
        result.append(row)
    return result
