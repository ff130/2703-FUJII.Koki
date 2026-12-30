from math import isqrt


def fundamental_x(d):
    """√d の連分数展開から近似分数 h/k を作り、h^2 - d*k^2 = 1 となる最小の h を返す。"""
    a0 = isqrt(d)
    m, q, a = 0, 1, a0
    h_prev, h = 1, a0
    k_prev, k = 0, 1
    while h * h - d * k * k != 1:
        m = a * q - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        h_prev, h = h, a * h + h_prev
        k_prev, k = k, a * k + k_prev
    return h


def solve(n):
    best_d, best_x = 0, 0
    for d in range(2, n + 1):
        if isqrt(d) ** 2 == d:
            continue
        x = fundamental_x(d)
        if x > best_x:
            best_d, best_x = d, x
    return best_d


def test_example():
    b = solve(7)
    expected = 5
    assert b == expected


def test_tema():
    b = solve(1000)
    expected = 661
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
