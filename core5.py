def solve(A):
    # Возвращает номера k (с единицы), для которых строка k совпадает
    # со столбцом k, и сумму элементов строк с отрицательными числами
    ks = []
    for k in range(len(A)):
        equal = True
        for j in range(len(A)):
            if A[k][j] != A[j][k]:
                equal = False
                break
        if equal:
            ks.append(k + 1)

    total = 0
    for row in A:
        has_negative = False
        for v in row:
            if v < 0:
                has_negative = True
                break
        if has_negative:
            for v in row:
                total += v

    return ks, total
