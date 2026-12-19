def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode == "row":
        return [sum(row) / len(row) for row in matrix]
    return [
        sum(matrix[r][c] for r in range(len(matrix))) / len(matrix)
        for c in range(len(matrix[0]))
    ]