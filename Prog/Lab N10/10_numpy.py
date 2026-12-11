# Лабораторная работа 10 (версия на numpy)
# Матрицы
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 30.11.2026
# Вариант 13
# Переменные:
#   n - количество строк (n = 2), m - количество столбцов,
#   a, b - матрицы A и B (numpy.ndarray),
#   amini - номер столбца с минимальным элементом матрицы A,
#   bmini - номер столбца с минимальным элементом матрицы B

import numpy as np

n, m = 2, int(input("Введите количество столбцов матриц: "))

print(f"Введите строки матрицы A по {m} элементов:")
a = np.array([np.fromstring(input(), dtype=int, sep=' ') for i in range(n)])

print(f"Введите строки матрицы B по {m} элементов:")
b = np.array([np.fromstring(input(), dtype=int, sep=' ') for i in range(n)])

amini = int(np.argmin(a)) % m
bmini = int(np.argmin(b)) % m
a[:, amini], b[:, bmini] = b[:, bmini].copy(), a[:, amini].copy()

print(f"Матрица A:")
for row in a:
    print(*row)
print(f"Матрица B:")
for row in b:
    print(*row)
