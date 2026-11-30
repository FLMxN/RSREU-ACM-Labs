# Лабораторная работа 14
# Строки
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 21.11.2026
# Вариант 13
# Переменные:
#   text1, text2 - исходные предложения
#   words1, words2 - списки слов первого и второго предложений
#   word - текущее слово
#   i - текущий символ
#   w - очередное слово первого предложения


def read_sentences() -> tuple[str, str]:
    """Читает два предложения."""
    text1 = input()
    text2 = input()
    return text1, text2


def split_words(sentence: str) -> list[str]:
    """Разбивает предложение на слова."""
    words: list[str] = []
    word = ""
    for i in sentence.strip():
        if i == " ":
            if word == "":
                word += i
            else:
                words.append(word)
                word = ""
        else:
            word += i
    if word != "":
        words.append(word)
    return words


def print_unique(words1: list[str], words2: list[str]) -> None:
    """Печатает слова первого предложения, которых нет во втором."""
    for w in words1:
        if w not in words2:
            print(w)


def main() -> None:
    text1, text2 = read_sentences()
    words1 = split_words(text1)
    words2 = split_words(text2)
    print_unique(words1, words2)


if __name__ == "__main__":
    main()
