import math

from core4 import find_max, product_between_zeros, rearrange
from core5 import solve


def z1(alpha_deg):
    # Первая формула варианта 7
    return math.sin(math.radians(alpha_deg) / 2) * math.sin(math.radians(45))


def z2(alpha_deg):
    # Вторая формула варианта 7
    return math.sqrt((1 - math.cos(math.radians(alpha_deg))) / 4)


def process(data):
    # Выполняет все три задачи и собирает результат в словарь
    result = {}

    r1 = z1(data["alpha"])
    r2 = z2(data["alpha"])
    result["lab01"] = {
        "z1": round(r1, 10),
        "z2": round(r2, 10),
        "equal": math.isclose(r1, r2),
    }

    arr = data["array"]
    pos, value = find_max(arr)
    result["lab04"] = {
        "max_position": pos,
        "max_value": value,
        "product": product_between_zeros(arr),
        "transformed": rearrange(arr),
    }

    ks, total = solve(data["matrix"])
    result["lab05"] = {
        "matching_k": ks,
        "total": total,
    }

    return result
