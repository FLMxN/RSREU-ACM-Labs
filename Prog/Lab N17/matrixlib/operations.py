"""Арифметические операции над матрицами."""

from .validation import Matrix, require_same_order


def subtract(a: Matrix, b: Matrix) -> Matrix:
    """Возвращает разность матриц A - B."""
    require_same_order(a, b)
    size = len(a)
    result: Matrix = []
    for i in range(size):
        row: list[float] = []
        for j in range(size):
            row.append(a[i][j] - b[i][j])
        result.append(row)
    return result


def multiply(a: Matrix, b: Matrix) -> Matrix:
    """Возвращает произведение матриц A * B."""
    require_same_order(a, b)
    size = len(a)
    result: Matrix = []
    for i in range(size):
        row: list[float] = []
        for j in range(size):
            total = 0.0
            for k in range(size):
                total += a[i][k] * b[k][j]
            row.append(total)
        result.append(row)
    return result
