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

n, m = 2, int(input())

print("Введите матрицу A:")
a = np.array([np.fromstring(input(), dtype=int, sep=' ') for i in range(n)])

print("Введите матрицу B:")
b = np.array([np.fromstring(input(), dtype=int, sep=' ') for i in range(n)])

amini = int(np.argmin(a)) % m
bmini = int(np.argmin(b)) % m
a[:, amini], b[:, bmini] = b[:, bmini].copy(), a[:, amini].copy()

print("Матрица A:")
for row in a:
    print(*row)
print("Матрица B:")
for row in b:
    print(*row)
