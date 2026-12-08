import math
import random
import turtle

from core import piecewise


def series_sum(x, eps):
    # Сумма ряда арктангенса: a_{n+1} = -a_n * x^2 * (2n+1)/(2n+3)
    term = x
    s = 0.0
    n = 0
    while abs(term) > eps:
        s += term
        n += 1
        term = -term * x * x * (2 * n - 1) / (2 * n + 1)
    return s, n


def monte_carlo(R, n):
    # Метод Монте-Карло: точки равномерно в прямоугольнике [-R; R] x [-3R; 3R]
    # площадью 12R^2. Мишень: круг радиуса R с центром (0; R) и прямоугольник
    # [-R; R] x [-2R; -R]. Точная площадь: pi*R^2 + 2*R^2
    random.seed(7)
    xs = [random.uniform(-R, R) for _ in range(n)]
    ys = [random.uniform(-3 * R, 3 * R) for _ in range(n)]
    hits = 0
    points = []
    for x, y in zip(xs, ys):
        if (x * x + (y - R) ** 2 <= R * R) or (-R <= x <= R and -2 * R <= y <= -R):
            hits += 1
            points.append((x, y))
    exact = math.pi * R ** 2 + 2 * R ** 2
    area = 12 * R ** 2 * hits / n
    err = abs(area - exact) / exact * 100
    return hits, area, exact, err, points


def _start(x_min, y_min, x_max, y_max):
    # Окно turtle в реальных координатах, анимация отключена для скорости
    screen = turtle.Screen()
    screen.setworldcoordinates(x_min, y_min, x_max, y_max)
    screen.tracer(0)
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    return screen, t


def _axes(t, x_min, x_max, y_min, y_max):
    # Оси координат серым цветом
    t.pencolor("gray")
    t.goto(x_min, 0)
    t.pendown()
    t.goto(x_max, 0)
    t.penup()
    t.goto(0, y_min)
    t.pendown()
    t.goto(0, y_max)
    t.penup()
    t.pencolor("black")


def plot_function(a, b, h):
    # График кусочной функции по точкам с шагом h
    xs = []
    x = a
    while x <= b + h / 2:
        xs.append(round(x, 10))
        x += h
    ys = [piecewise(x) for x in xs]

    y_min = min(ys) - 1
    y_max = max(ys) + 1
    screen, t = _start(a, y_min, b, y_max)
    _axes(t, a, b, y_min, y_max)

    t.goto(xs[0], ys[0])
    t.pendown()
    for x, y in zip(xs, ys):
        t.goto(x, y)
    t.penup()
    screen.update()
    screen.exitonclick()


def draw_target(R, points):
    # Мишень: круг радиуса R с центром (0; R) и прямоугольник [-R; R] x [-2R; -R],
    # поверх - случайные точки
    screen, t = _start(-R, -3 * R, R, 3 * R)
    _axes(t, -R, R, -3 * R, 3 * R)

    t.pencolor("blue")
    t.goto(0, 0)
    t.pendown()
    t.circle(R)
    t.penup()
    t.goto(-R, -2 * R)
    t.pendown()
    t.goto(R, -2 * R)
    t.goto(R, -R)
    t.goto(-R, -R)
    t.goto(-R, -2 * R)
    t.penup()

    t.pencolor("red")
    for x, y in points:
        t.goto(x, y)
        t.dot(2)
    t.penup()
    screen.update()
    screen.exitonclick()


def plot_series(a, b, h, eps):
    # График арккотангенса, ординаты - через сумму ряда с точностью eps
    xs = []
    x = a
    while x <= b + h / 2:
        xs.append(round(x, 10))
        x += h
    ys = []
    for x in xs:
        s, n = series_sum(x, eps)
        ys.append(math.pi / 2 - s)

    y_min = min(ys) - 0.2
    y_max = max(ys) + 0.2
    screen, t = _start(a, y_min, b, y_max)
    _axes(t, a, b, y_min, y_max)

    t.goto(xs[0], ys[0])
    t.pendown()
    for x, y in zip(xs, ys):
        t.goto(x, y)
    t.penup()
    screen.update()
    screen.exitonclick()
