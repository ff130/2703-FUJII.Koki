from math import isqrt


def period(N):
    a0 = isqrt(N)
    if a0 * a0 == N:
        return 0
    m, d, a = 0, 1, a0
    p = 0
    while a != 2 * a0:
        m = d * a - m
        d = (N - m * m) // d
        a = (a0 + m) // d
        p += 1
    return p


def solve(n):
    return sum(1 for N in range(2, n + 1) if period(N) % 2 == 1)


def test_example():
    b = solve(13)
    expected = 4
    assert b == expected


def test_tema():
    b = solve(10000)
    expected = 1322
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
