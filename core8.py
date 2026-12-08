import math


def series_sum(x, eps):
    # Сумма ряда для арктангенса: a_{n+1} = -a_n * x^2 * (2n+1)/(2n+3).
    # Суммирование идёт, пока модуль члена больше eps
    term = x
    s = 0.0
    n = 0
    while abs(term) > eps:
        s += term
        n += 1
        term = -term * x * x * (2 * n - 1) / (2 * n + 1)
    return s


def first_function(x, eps):
    # Первая кривая: арктангенс, вычисленный через сумму ряда
    return series_sum(x, eps)


def second_function(x, b):
    # Вторая кривая: арктангенс со сдвигом по вертикали на b
    return math.atan(x) + b
