from core5 import solve

N = 8


def read_matrix():
    print(f"Введите {N} строк матрицы, по {N} чисел через пробел:")
    matrix = []
    for i in range(N):
        while True:
            line = input(f"Строка {i + 1}: ")
            parts = line.split()
            if len(parts) == N:
                try:
                    matrix.append([int(p) for p in parts])
                    break
                except ValueError:
                    print("Ошибка: нужно ввести целые числа")
            else:
                print(f"Ошибка: нужно ровно {N} чисел через пробел")
    return matrix


def main():
    A = read_matrix()
    ks, total = solve(A)
    print("Номера k, где строка k совпадает со столбцом k:", *ks)
    print(f"Сумма элементов строк с отрицательными числами: {total}")


if __name__ == "__main__":
    main()
