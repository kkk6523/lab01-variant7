from core import piecewise, hit


def main():
    task = input("Задание (1 - функция, 2 - мишень): ")

    if task == "1":
        x = float(input("x = "))
        print("y =", piecewise(x))
    elif task == "2":
        x = float(input("x = "))
        y = float(input("y = "))
        R = float(input("R = "))
        if hit(x, y, R):
            print("Попадание")
        else:
            print("Промах")
    else:
        print("Ошибка: нужно ввести 1 или 2")


if __name__ == "__main__":
    main()
