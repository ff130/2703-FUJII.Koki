from functools import lru_cache


def digit_square_sum(n):
    s = 0
    while n:
        n, d = divmod(n, 10)
        s += d * d
    return s


@lru_cache(maxsize=None)
def solve(m):
    """m から各桁の2乗の和をくり返したとき、最後に行き着く数(1 か 89)を返す。"""
    seen = []
    n = m
    while n != 1 and n != 89:
        seen.append(n)
        n = digit_square_sum(n)
    return n


def count89(limit):
    """1 <= m < limit (limit は 10 の累乗) で solve(m) == 89 となる m の個数。

    m と、その各桁の2乗の和 s は同じ数に行き着くので、
    s ごとに「各桁の2乗の和が s になる m の個数」を桁ごとの動的計画法で数える。
    """
    digits = len(str(limit)) - 1
    counts = [1]  # counts[s] = 各桁の2乗の和が s になる、桁数 k 以下の数の個数
    for _ in range(digits):
        new = [0] * (len(counts) + 81)
        for s, c in enumerate(counts):
            if c:
                for d in range(10):
                    new[s + d * d] += c
        counts = new
    # s = 0 は m = 0 だけなので除く
    return sum(c for s, c in enumerate(counts) if s > 0 and solve(s) == 89)


def test_example():
    b = solve(44)
    expected = 1
    assert b == expected
    b = solve(85)
    expected = 89
    assert b == expected


def test_tema():
    b = count89(10**7)
    expected = 8581146
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = count89(10**7)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
