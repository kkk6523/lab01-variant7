from core3 import tabulate, shoot, series


def main():
    task = input("Задание (1 - таблица, 2 - выстрелы, 3 - ряд): ")

    if task == "1":
        a = float(input("Начало отрезка a = "))
        b = float(input("Конец отрезка b = "))
        h = float(input("Шаг h = "))
        for x, y in tabulate(a, b, h):
            print(f"x = {x:6.2f}   y = {y:8.4f}")
    elif task == "2":
        R = float(input("Радиус мишени R = "))
        for i, (x, y, result) in enumerate(shoot(R), start=1):
            print(f"Выстрел {i:2d}: ({x:6.2f}; {y:6.2f})  {result}")
    elif task == "3":
        a = float(input("Начало отрезка a = "))
        b = float(input("Конец отрезка b = "))
        h = float(input("Шаг h = "))
        eps = float(input("Точность eps = "))
        for x, s, n, err in series(a, b, h, eps):
            print(f"x = {x:5.2f}   сумма = {s:.6f}   членов = {n:3d}   ошибка = {err:.2e}")
    else:
        print("Ошибка: нужно ввести 1, 2 или 3")


if __name__ == "__main__":
    main()
