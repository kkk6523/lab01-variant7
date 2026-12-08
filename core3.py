import math
import random
from core import piecewise, hit


def tabulate(a, b, h):
    # Таблица значений кусочной функции варианта 7 на [a; b] с шагом h
    x = a
    while x <= b + h / 2:
        yield x, piecewise(x)
        x += h


def shoot(R, count=10):
    # Десять случайных выстрелов: точки в квадрате [-R; R] x [-R; R],
    # попадание проверяет функция hit из второй лабораторной
    for _ in range(count):
        x = random.uniform(-R, R)
        y = random.uniform(-R, R)
        yield x, y, "Попадание" if hit(x, y, R) else "Промах"


def series(a, b, h, eps):
    # Суммирование ряда арктангенса: a_{n+1} = -a_n * x^2 * (2n+1)/(2n+3),
    # ряд сходится при |x| <= 1
    x = a
    while x <= b + h / 2:
        if abs(x) > 1:
            yield x, float("nan"), 0, float("nan")
        else:
            term = x          # первый член: x^(2*0+1)/(2*0+1) = x
            s = 0.0
            n = 0
            while abs(term) > eps:
                s += term
                n += 1
                term = -term * x * x * (2 * n - 1) / (2 * n + 1)
            err = abs(s - math.atan(x))
            yield x, s, n, err
        x = round(x + h, 10)
