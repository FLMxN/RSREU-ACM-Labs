# Лабораторная работа 18
# Графика: модуль turtle
# Программист: Машталеров Я.О., группа 643
# Принял: асс. Соколов Е.А., доц. Дмитриева Т.А.
# Дата: 07.12.2026
# Задание 13. Стилизованное изображение грузового автомобиля
# Линейный вариант: весь рисунок выполняется последовательно, без функций
# Переменные:
#   size - коэффициент масштаба рисунка
#   r - радиус колеса

import turtle

BLACK = 'black'
WHITE = 'white'
size = 1.4
r = 28

screen = turtle.Screen()
screen.title('Лабораторная работа 18 - грузовик')
screen.setup(700, 460)
screen.bgcolor(WHITE)
turtle.speed(0)
turtle.pensize(3)

turtle.penup()
turtle.goto(-5 * size, 33 * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.fillcolor(BLACK)
turtle.begin_fill()
turtle.goto(165 * size, 33 * size)
turtle.goto(165 * size, 155 * size)
turtle.goto(-5 * size, 155 * size)
turtle.goto(-5 * size, 33 * size)
turtle.end_fill()

turtle.penup()
turtle.goto(-155 * size, 28 * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.fillcolor(BLACK)
turtle.begin_fill()
turtle.goto(-155 * size, 90 * size)
turtle.goto(-128 * size, 125 * size)
turtle.goto(-5 * size, 125 * size)
turtle.goto(-5 * size, 28 * size)
turtle.goto(-155 * size, 28 * size)
turtle.end_fill()

turtle.penup()
turtle.goto(-142 * size, 90 * size)
turtle.pendown()
turtle.pencolor(WHITE)
turtle.fillcolor(WHITE)
turtle.begin_fill()
turtle.goto(-125 * size, 112 * size)
turtle.goto(-62 * size, 112 * size)
turtle.goto(-62 * size, 90 * size)
turtle.goto(-142 * size, 90 * size)
turtle.end_fill()

turtle.pensize(5)
turtle.penup()
turtle.goto(-155 * size, 33 * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.goto(165 * size, 33 * size)

turtle.pensize(3)
turtle.penup()
turtle.goto(-171 * size, 14 * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.fillcolor(BLACK)
turtle.begin_fill()
turtle.goto(-147 * size, 14 * size)
turtle.goto(-147 * size, 28 * size)
turtle.goto(-171 * size, 28 * size)
turtle.goto(-171 * size, 14 * size)
turtle.end_fill()

turtle.penup()
turtle.goto(-120 * size, -r * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.fillcolor(BLACK)
turtle.begin_fill()
turtle.circle(r * size)
turtle.end_fill()

turtle.penup()
turtle.goto(-120 * size, -r / 3 * size)
turtle.pendown()
turtle.pencolor(WHITE)
turtle.fillcolor(WHITE)
turtle.begin_fill()
turtle.circle(r / 3 * size)
turtle.end_fill()

turtle.penup()
turtle.goto(108 * size, -r * size)
turtle.pendown()
turtle.pencolor(BLACK)
turtle.fillcolor(BLACK)
turtle.begin_fill()
turtle.circle(r * size)
turtle.end_fill()

turtle.penup()
turtle.goto(108 * size, -r / 3 * size)
turtle.pendown()
turtle.pencolor(WHITE)
turtle.fillcolor(WHITE)
turtle.begin_fill()
turtle.circle(r / 3 * size)
turtle.end_fill()

turtle.hideturtle()
screen.exitonclick()
