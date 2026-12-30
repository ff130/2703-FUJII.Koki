from itertools import count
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


def generate():
    """条件を満たす合成数を小さい順に生成する"""
    for n in count(2):
        if gcd(n, 10) == 1 and is_composite(n) and (n - 1) % repunit_order(n) == 0:
            yield n


_generator = generate()
_found = []  # 見つかった数を保存し、次の呼び出しでは続きから探す


def solve(i):
    """条件を満たす合成数のうち、小さい方から i 番目のものを返す"""
    while len(_found) < i:
        _found.append(next(_generator))
    return _found[i - 1]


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
