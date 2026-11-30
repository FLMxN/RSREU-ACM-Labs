"""Проверка корректности матриц."""

Matrix = list[list[float]]


def is_square(matrix: Matrix) -> bool:
    """Проверяет, является ли матрица непустой и квадратной."""
    size = len(matrix)
    if size == 0:
        return False
    for row in matrix:
        if len(row) != size:
            return False
    return True


def require_square(matrix: Matrix) -> None:
    """Вызывает исключение, если матрица не квадратная."""
    if not is_square(matrix):
        raise ValueError('матрица должна быть непустой и квадратной')


def require_same_order(a: Matrix, b: Matrix) -> None:
    """Вызывает исключение, если матрицы имеют разный порядок."""
    require_square(a)
    require_square(b)
    if len(a) != len(b):
        raise ValueError('матрицы должны быть одного порядка')
