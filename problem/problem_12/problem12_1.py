def count_divisors(m):
    """素因数分解から約数の個数を求める。"""
    count = 1
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        count *= e + 1
        p += 1
    if m > 1:
        count *= 2
    return count


def solve(k):
    # T(n) = n(n+1)/2 で、n と n+1 は互いに素なので、
    # 約数の個数は 2 つの因子の約数の個数の積になる
    n = 1
    while True:
        if n % 2 == 0:
            a, b = n // 2, n + 1
        else:
            a, b = n, (n + 1) // 2
        if count_divisors(a) * count_divisors(b) > k:
            return n * (n + 1) // 2
        n += 1


def test_example():
    b = solve(5)
    expected = 28
    assert b == expected


def test_tema():
    b = solve(500)
    expected = 76576500
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(500)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
