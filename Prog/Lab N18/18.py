# Лабораторная работа 18
# Графика: модуль turtle
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 07.12.2026
# Задание 13. Стилизованное изображение грузового автомобиля
# Переменные:
#   size - коэффициент масштаба рисунка
#   points - список вершин многоугольника
#   x, y - координаты точки (центра, левого нижнего угла)
#   w, h - ширина и высота прямоугольника
#   r - радиус окружности (колеса)
#   fill - цвет заливки фигуры

import turtle

BLACK = 'black'
WHITE = 'white'

# Масштаб: все размеры ниже заданы в "условных" единицах
size = 1.4


def jump(x: float, y: float) -> None:
    """Перемещает черепашку в точку (x, y) без рисования линии."""
    turtle.penup()
    turtle.goto(x * size, y * size)
    turtle.pendown()


def polygon(points: list, fill: str = BLACK) -> None:
    """Рисует закрашенный многоугольник по списку вершин."""
    jump(*points[0])
    turtle.pencolor(fill)
    turtle.fillcolor(fill)
    turtle.begin_fill()
    for x, y in points[1:]:
        turtle.goto(x * size, y * size)
    turtle.goto(points[0][0] * size, points[0][1] * size)
    turtle.end_fill()


def rectangle(x: float, y: float, w: float, h: float, fill: str = BLACK) -> None:
    """Прямоугольник с левым нижним углом (x, y), шириной w и высотой h."""
    polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill)


def circle(x: float, y: float, r: float, fill: str = BLACK) -> None:
    """Закрашенная окружность с центром (x, y) и радиусом r."""
    jump(x, y - r)
    turtle.pencolor(fill)
    turtle.fillcolor(fill)
    turtle.begin_fill()
    turtle.circle(r * size)
    turtle.end_fill()


def line(x1: float, y1: float, x2: float, y2: float, fill: str = BLACK) -> None:
    """Отрезок прямой из точки (x1, y1) в точку (x2, y2)."""
    jump(x1, y1)
    turtle.pencolor(fill)
    turtle.goto(x2 * size, y2 * size)


def wheel(x: float, y: float, r: float) -> None:
    """Колесо: чёрная шина и белая ступица."""
    circle(x, y, r, BLACK)
    circle(x, y, r / 3, WHITE)


def draw_truck() -> None:
    """Рисует стилизованный грузовик."""
    turtle.speed(0)
    turtle.pensize(3)

    # Кузов (грузовой отсек)
    rectangle(-5, 33, 170, 122, BLACK)

    # Кабина со скошенной передней частью
    polygon([(-155, 28), (-155, 90), (-128, 125), (-5, 125), (-5, 28)], BLACK)

    # Стекло кабины
    polygon([(-142, 90), (-125, 112), (-62, 112), (-62, 90)], WHITE)

    # Рама автомобиля
    turtle.pensize(5)
    line(-155, 33, 165, 33)

    # Передний бампер (перед кабиной, не задевает колесо)
    turtle.pensize(3)
    rectangle(-171, 14, 24, 14, BLACK)

    # Колёса
    wheel(-120, 0, 28)
    wheel(108, 0, 28)


def main() -> None:
    screen = turtle.Screen()
    screen.title('Лабораторная работа 18 - грузовик')
    screen.setup(700, 460)
    screen.bgcolor(WHITE)

    draw_truck()

    turtle.hideturtle()
    screen.exitonclick()    # окно закрывается по щелчку мыши


if __name__ == '__main__':
    main()
