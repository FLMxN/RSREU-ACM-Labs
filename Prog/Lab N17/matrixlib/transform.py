"""Преобразования матриц."""

from .validation import Matrix, require_square


def to_upper_triangular(matrix: Matrix) -> Matrix:
    """Приводит матрицу к верхнетреугольному виду методом Гаусса."""
    require_square(matrix)
    size = len(matrix)
    result: Matrix = []
    for row in matrix:
        result.append(row[:])

    for column in range(size):
        pivot = -1
        for row in range(column, size):
            if result[row][column] != 0:
                pivot = row
                break
        if pivot == -1:
            continue
        if pivot != column:
            result[column], result[pivot] = result[pivot], result[column]

        for row in range(column + 1, size):
            factor = result[row][column] / result[column][column]
            for j in range(column, size):
                result[row][j] -= factor * result[column][j]
    return result
