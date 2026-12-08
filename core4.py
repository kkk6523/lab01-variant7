def find_max(arr):
    # Первое вхождение максимума: сравнение строгое, поэтому
    # из равных максимумов выбирается первый
    best_pos = 1
    best_val = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > best_val:
            best_val = arr[i]
            best_pos = i + 1
    return best_pos, best_val


def product_between_zeros(arr):
    # Произведение элементов, стоящих между первым и вторым нулями.
    # Если нулей меньше двух - произведение не определено (None),
    # если нули соседние - перемножается пустой набор, результат 1
    zeros = [i for i, v in enumerate(arr) if v == 0]
    if len(zeros) < 2:
        return None
    product = 1
    for v in arr[zeros[0] + 1:zeros[1]]:
        product *= v
    return product


def rearrange(arr):
    # Сначала элементы нечётных позиций, затем чётных,
    # взаимный порядок внутри каждой группы сохраняется
    return arr[0::2] + arr[1::2]
