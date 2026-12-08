import math


def piecewise(x):
    # Кусочная функция варианта 7
    if x < 0:
        return -x
    elif x <= 4:
        # полуокружность радиуса 4 с центром (4; 0)
        return math.sqrt(max(0.0, 16 - (x - 4) ** 2))
    elif x <= 5:
        return 0.0
    else:
        return -1.0


def hit(x, y, R):
    # Попадание точки (x; y) в объединение круга и прямоугольника.
    # Граница включается в область (нестрогое сравнение <=).
    in_circle = x * x + y * y <= R * R
    in_rect = -R <= x <= 0 and 0 <= y <= R
    return in_circle or in_rect
