# Лабораторная работа 16 (задание 16_2)
# Текстовые файлы
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 30.11.2026
# Вариант 13
# Переменные:
#   mode - номер режима работы программы
#   n - количество строк файла Data.txt
#   data_file - имя входного файла
#   result_file - имя файла результата
#   line - очередная строка файла
#   length - длина очередной строки
#   run - текущая возрастающая последовательность букв
#   best_run - самая длинная возрастающая последовательность букв
#   best_line_no - номер строки с самой длинной последовательностью
#   best_line - найденная строка
#   numbers - все числа, найденные в строке
#   number - наибольшее число строки

import random
import re

DATA_FILE = 'Data.txt'
RESULT_FILE = 'Result.txt'
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
DIGITS = '0123456789'
ALPHABET = LETTERS + DIGITS


def generate_file(n: int) -> None:
    """Режим 1: формирование Data.txt из n случайных строк."""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        for _ in range(n):
            length = random.randint(10, 100)
            line = ''.join(random.choice(ALPHABET) for _ in range(length))
            f.write(line + '\n')


def longest_letter_run(line: str) -> str:
    """Возвращает самую длинную возрастающую последовательность букв."""
    best_run = ''
    run = ''
    for ch in line:
        if 'A' <= ch <= 'Z':
            if run and ch > run[-1]:
                run += ch
            else:
                run = ch
            if len(run) > len(best_run):
                best_run = run
        else:
            run = ''
    return best_run


def find_best_line(data_file: str) -> tuple[int, str, str]:
    """Ищет строку с самой длинной возрастающей последовательностью букв."""
    best_line_no = 0
    best_line = ''
    best_run = ''
    with open(data_file, 'r', encoding='utf-8') as f:
        for line_no, line in enumerate(f, 1):
            line = line.rstrip('\n')
            run = longest_letter_run(line)
            # при равной длине остаётся более ранняя строка
            if len(run) > len(best_run):
                best_run = run
                best_line_no = line_no
                best_line = line
    return best_line_no, best_line, best_run


def max_number_in_line(line: str) -> int | None:
    """Возвращает наибольшее число строки или None, если чисел нет."""
    numbers = [int(s) for s in re.findall(r'\d+', line)]
    if not numbers:
        return None
    return max(numbers)


def process_file(data_file: str, result_file: str) -> None:
    """Режим 2: обработка входного файла, результат записывается в выходной."""
    line_no, line, run = find_best_line(data_file)
    with open(result_file, 'w', encoding='utf-8') as f:
        if line_no == 0:
            f.write('В файле нет букв.\n')
        else:
            f.write('Номер строки: {}\n'.format(line_no))
            f.write('Самая длинная возрастающая последовательность букв: {}\n'.format(run))
            f.write('Длина последовательности: {}\n'.format(len(run)))
            number = max_number_in_line(line)
            if number is None:
                f.write('В найденной строке нет чисел.\n')
            else:
                f.write('Наибольшее число в строке: {}\n'.format(number))


def main() -> None:
    try:
        mode = int(input('Режим (1 - формирование Data.txt, 2 - обработка): '))
        if mode == 1:
            n = int(input('Количество строк: '))
            generate_file(n)
            print('Файл Data.txt сформирован.')
        elif mode == 2:
            process_file(DATA_FILE, RESULT_FILE)
            print('Результат записан в файл Result.txt.')
        else:
            print('Неверный номер режима.')
    except ValueError:
        print('Ошибка: введено не целое число.')
    except OSError:
        print('Ошибка при работе с файлом!')


if __name__ == '__main__':
    main()
