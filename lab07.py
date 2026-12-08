from core7 import plot_function, monte_carlo, draw_target, plot_series

MAX_N = 10000


def main():
    task = input("Задание (1 - график функции, 2 - Монте-Карло, 3 - график ряда): ")

    if task == "1":
        a = float(input("Начало отрезка a = "))
        b = float(input("Конец отрезка b = "))
        h = float(input("Шаг h = "))
        plot_function(a, b, h)
    elif task == "2":
        R = float(input("Радиус мишени R = "))
        n = int(input("Число испытаний N = "))
        if n > MAX_N:
            print(f"Ошибка: число испытаний не более {MAX_N}")
            return
        hits, area, exact, err, points = monte_carlo(R, n)
        print(f"Попаданий: {hits} из {n}")
        print(f"Оценка площади: {area:.4f}")
        print(f"Точная площадь: {exact:.8f}")
        print(f"Относительная ошибка: {err:.5f} %")
        draw_target(R, points)
    elif task == "3":
        a = float(input("Начало отрезка a = "))
        b = float(input("Конец отрезка b = "))
        h = float(input("Шаг h = "))
        plot_series(a, b, h, 0.001)
    else:
        print("Ошибка: нужно ввести 1, 2 или 3")


if __name__ == "__main__":
    main()
