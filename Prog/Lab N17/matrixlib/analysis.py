"""Анализ элементов матрицы."""

from .validation import Matrix, require_square


def max_below_main_diagonal(matrix: Matrix) -> float:
    """Возвращает максимальный элемент ниже главной диагонали."""
    require_square(matrix)
    size = len(matrix)
    if size < 2:
        raise ValueError('ниже главной диагонали нет элементов')

    maximum = matrix[1][0]
    for i in range(1, size):
        for j in range(i):
            if matrix[i][j] > maximum:
                maximum = matrix[i][j]
    return maximum
