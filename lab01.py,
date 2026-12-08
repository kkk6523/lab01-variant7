import math

def z1(alpha_deg):
    # первая формула варианта 7
    return math.sin(math.radians(alpha_deg) / 2) * math.sin(math.radians(45))

def z2(alpha_deg):
    # вторая формула варианта 7
    return math.sqrt((1 - math.cos(math.radians(alpha_deg))) / 4)

def main():
    try:
        alpha = float(input("Введите угол в градусах: "))
    except ValueError:
        print("Ошибка: нужно ввести число")
        return
    r1 = z1(alpha)
    r2 = z2(alpha)
    print(f"z1 = {r1:.10f}")
    print(f"z2 = {r2:.10f}")
    print("Совпадение:", "Да" if math.isclose(r1, r2) else "Нет")

if __name__ == "__main__":
    main()
0
