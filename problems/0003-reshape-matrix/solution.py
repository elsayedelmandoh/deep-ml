def reshape_matrix(a: list[list[int | float]], new_shape: tuple[int, int]) -> list[list[int | float]]:
    rows, cols = new_shape
    flat = [value for row in a for value in row]
    if len(flat) != rows * cols:
        return []
    return [flat[i * cols : (i + 1) * cols] for i in range(rows)]
