def totient(n):
    """オイラーのトーシェント関数 φ(n)。"""
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result


def capped_tetration(a, b, limit):
    """a↑↑b が limit 未満ならその値を、limit 以上なら None を返す。"""
    if a == 1:
        return 1
    value = a
    if value >= limit:
        return None
    for _ in range(b - 1):
        result = 1
        for _ in range(value):
            result *= a
            if result >= limit:
                return None
        value = result
    return value


def tetration_mod(a, b, m):
    """a↑↑b mod m を返す。"""
    if m == 1:
        return 0
    if b == 1:
        return a % m
    # 指数が m 未満なら、正確な指数でそのまま計算する
    exponent = capped_tetration(a, b - 1, m)
    if exponent is not None:
        return pow(a, exponent, m)
    # 指数が m 以上(>= log2 m)なら、一般化オイラーの定理で指数を縮める
    phi = totient(m)
    return pow(a, tetration_mod(a, b - 1, phi) + phi, m)


def solve(a, b, d):
    return tetration_mod(a, b, 10**d)


def test_example():
    b = solve(3, 2, 2)
    expected = 27
    assert b == expected
    b = solve(3, 3, 13)
    expected = 7625597484987
    assert b == expected


def test_tema():
    b = solve(1777, 1855, 8)
    expected = 95962097
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1777, 1855, 8)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
