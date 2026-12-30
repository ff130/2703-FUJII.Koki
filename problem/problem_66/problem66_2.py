from math import isqrt


def pell_min_x(d):
    """√d の連分数の近似分数 p/q を順に求め、p^2 - d*q^2 = 1 となる最小の p を返す。"""
    a0 = isqrt(d)
    m, den, a = 0, 1, a0
    p0, p1 = 1, a0
    q0, q1 = 0, 1
    while p1 * p1 - d * q1 * q1 != 1:
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
    return p1


def solve(n):
    candidates = (d for d in range(2, n + 1) if isqrt(d) ** 2 != d)
    return max(candidates, key=pell_min_x)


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
