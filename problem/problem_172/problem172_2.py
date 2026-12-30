from fractions import Fraction
from math import factorial


def _strings(length, caps):
    """長さ length の数字列で、数字 d が caps[d] 回以下のものの個数(指数型母関数)。"""
    if length < 0:
        return 0
    poly = [Fraction(1)]
    for cap in caps:
        factor = [Fraction(1, factorial(k)) for k in range(cap + 1)]
        new = [Fraction(0)] * min(len(poly) + cap, length + 1)
        for i, a in enumerate(poly):
            for k, f in enumerate(factor):
                if i + k <= length:
                    new[i + k] += a * f
        poly = new
    if length >= len(poly):
        return 0
    return int(poly[length] * factorial(length))


def solve(n=18):
    # 先頭の0を許した全体から、先頭が0のもの(残り n-1 桁で 0 は2回まで)を引く
    total = _strings(n, [3] * 10)
    leading_zero = _strings(n - 1, [2] + [3] * 9)
    return total - leading_zero


def test_example():
    for n, expected in [(4, 8991), (5, 89586), (6, 888570)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(18)
    expected = 227485267000992000
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(18)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
