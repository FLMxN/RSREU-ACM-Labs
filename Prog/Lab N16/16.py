# Лабораторная работа 16
# Бинарные файлы
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 30.11.2026
# Вариант 2
# Переменные:
#   mode - номер режима работы программы
#   n - количество компонент
#   i - номер компоненты
#   y - значение i-й компоненты
#   data - очередные 8 байт, прочитанные из файла
#   value - прочитанное значение компоненты
#   negatives - количество отрицательных значений

import struct
from math import sin, cos, pi

DATA_FILE = 'numbers.bin'
RESULT_FILE = 'Result.txt'


def component(i: int) -> float:
    """Возвращает значение i-й компоненты по формуле варианта."""
    if i <= 8:
        return sin(i * pi / 8)
    return 4 * cos(i * (pi + 1) / 5)


def generate_file(n: int) -> None:
    """Режим 1: запись n компонент в бинарный файл и его закрытие."""
    with open(DATA_FILE, 'wb') as f:
        for i in range(1, n + 1):
            f.write(struct.pack('d', component(i)))


def count_negatives(file: str) -> int:
    """Чтение файла без знания количества компонент, подсчёт отрицательных."""
    negatives = 0
    with open(file, 'rb') as f:
        data = f.read(8)
        while len(data) == 8:
            value = struct.unpack('d', data)[0]
            if value < 0:
                negatives += 1
            data = f.read(8)
    return negatives


def process_file(file: str) -> None:
    """Режим 2: обработка бинарного файла, результат записывается в Result.txt."""
    negatives = count_negatives(file)
    with open(RESULT_FILE, 'w', encoding='utf-8') as f:
        f.write('Количество отрицательных значений: {}\n'.format(negatives))


def main() -> None:
    try:
        mode = int(input('Режим (1 - формирование numbers.bin, 2 - обработка): '))
        if mode == 1:
            generate_file(20)
            print('Файл numbers.bin сформирован.')
        elif mode == 2:
            process_file(DATA_FILE)
            print('Результат записан в файл Result.txt.')
        else:
            print('Неверный номер режима.')
    except ValueError:
        print('Ошибка: введено не целое число.')
    except OSError:
        print('Ошибка при работе с файлом!')


if __name__ == '__main__':
    main()
