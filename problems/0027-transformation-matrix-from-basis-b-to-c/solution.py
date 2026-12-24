def transform_basis(B, C):
    n = len(C)
    aug = [list(map(float, C[i])) + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        d = aug[col][col]
        aug[col] = [v / d for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                aug[r] = [v - factor * w for v, w in zip(aug[r], aug[col])]
    c_inv = [row[n:] for row in aug]
    return [[sum(c_inv[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
