from core4 import find_max, product_between_zeros, rearrange


def main():
    data = input("Введите массив через пробел: ")
    try:
        arr = [int(item) for item in data.split()]
    except ValueError:
        print("Ошибка: нужно ввести целые числа")
        return

    pos, value = find_max(arr)
    print(f"Первый максимум: позиция {pos}, значение {value}")

    result = product_between_zeros(arr)
    if result is None:
        print("Произведение не определено: в массиве нет двух нулей")
    else:
        print(f"Произведение между первым и вторым нулями: {result}")

    print("Перестановка:", rearrange(arr))


if __name__ == "__main__":
    main()
