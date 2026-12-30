from functools import lru_cache
from math import gcd, isqrt


def is_composite(n):
    return any(n % d == 0 for d in range(2, isqrt(n) + 1))


def repunit_order(n):
    """A(n): R(k) が n で割り切れる最小の正整数 k(GCD(n, 10) = 1 が前提)"""
    k = 1
    r = 1 % n
    while r != 0:
        r = (10 * r + 1) % n
        k += 1
    return k


@lru_cache(maxsize=None)
def satisfies(n):
    """n が条件を満たす合成数かどうか(solve を繰り返し呼ぶため結果を保存する)"""
    return gcd(n, 10) == 1 and is_composite(n) and (n - 1) % repunit_order(n) == 0


def solve(i):
    """条件を満たす合成数のうち、小さい方から i 番目のものを返す"""
    n = 1
    count = 0
    while count < i:
        n += 1
        if satisfies(n):
            count += 1
    return n


def test_example():
    for i, expected in [(1, 91), (2, 259), (3, 451), (4, 481), (5, 703)]:
        b = solve(i)
        assert b == expected


def test_tema():
    b = sum(solve(i) for i in range(1, 26))
    expected = 149253
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(i) for i in range(1, 26))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
