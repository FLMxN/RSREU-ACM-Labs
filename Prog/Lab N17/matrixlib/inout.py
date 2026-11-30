"""Ввод и вывод матриц."""

from .validation import Matrix


def read_matrix(name: str) -> Matrix:
    """Читает квадратную матрицу с клавиатуры."""
    size = int(input('Порядок матрицы {}: '.format(name)))
    if size <= 0:
        raise ValueError('порядок матрицы должен быть положительным')

    matrix: Matrix = []
    for i in range(size):
        parts = input('Строка {}: '.format(i + 1)).split()
        if len(parts) != size:
            raise ValueError('в строке должно быть {} чисел'.format(size))
        row: list[float] = []
        for part in parts:
            row.append(float(part))
        matrix.append(row)
    return matrix


def print_matrix(matrix: Matrix, title: str = 'Матрица') -> None:
    """Выводит матрицу на экран."""
    print(title)
    for row in matrix:
        cells: list[str] = []
        for value in row:
            cells.append('{:8.2f}'.format(value))
        print(' '.join(cells))
