# Лабораторная работа 17
# Создание и использование собственных модулей и пакетов
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 30.11.2026
# Вариант 13
# Переменные:
#   choice - номер выбранного пункта меню
#   a, b - исходные матрицы
#   result - матрица-результат
#   value - максимальный элемент ниже главной диагонали

from matrixlib.analysis import max_below_main_diagonal
from matrixlib.inout import print_matrix, read_matrix
from matrixlib.operations import multiply, subtract
from matrixlib.transform import to_upper_triangular


def show_menu() -> None:
    """Выводит меню программы."""
    print()
    print('1 - вычесть из одной матрицы другую')
    print('2 - перемножить две матрицы')
    print('3 - максимальный элемент ниже главной диагонали')
    print('4 - привести матрицу к верхнетреугольному виду')
    print('0 - выход')


def main() -> None:
    print('Обработка квадратных матриц')
    while True:
        show_menu()
        try:
            choice = int(input('Пункт меню: '))
        except ValueError:
            print('Ошибка: введите целое число.')
            continue

        if choice == 0:
            break

        try:
            if choice == 1:
                a = read_matrix('A')
                b = read_matrix('B')
                result = subtract(a, b)
                print_matrix(result, 'A - B =')
            elif choice == 2:
                a = read_matrix('A')
                b = read_matrix('B')
                result = multiply(a, b)
                print_matrix(result, 'A * B =')
            elif choice == 3:
                a = read_matrix('A')
                value = max_below_main_diagonal(a)
                print('Максимальный элемент ниже главной диагонали: {:g}'.format(value))
            elif choice == 4:
                a = read_matrix('A')
                result = to_upper_triangular(a)
                print_matrix(result, 'Верхнетреугольный вид:')
            else:
                print('Нет такого пункта меню.')
        except ValueError as error:
            print('Ошибка:', error)

    print('Работа завершена.')


if __name__ == '__main__':
    main()
