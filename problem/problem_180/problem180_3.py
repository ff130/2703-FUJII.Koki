from fractions import Fraction
from math import isqrt


def _sqrt_if_square(q):
    """有理数 q が有理数の平方ならその平方根、そうでなければ None。"""
    n, d = q.numerator, q.denominator
    sn, sd = isqrt(n), isqrt(d)
    if sn * sn == n and sd * sd == d:
        return Fraction(sn, sd)
    return None


def solve(k=35):
    # f_n(x,y,z) = (x+y+z)(x^n + y^n - z^n) と因数分解できる。
    # x+y+z > 0 より x^n + y^n = z^n が条件になる。
    # 正の有理数解をもつ整数 n は 1, 2, -1, -2 だけ
    # (|n| >= 3 はフェルマーの最終定理により不可、n = 0 は 2 = 1 で不可)。
    fracs = sorted({Fraction(a, b) for b in range(2, k + 1) for a in range(1, b)})
    allowed = set(fracs)
    sums = set()
    for i, x in enumerate(fracs):
        for y in fracs[i:]:
            zs = [x + y, x * y / (x + y)]  # n = 1, n = -1
            r = _sqrt_if_square(x * x + y * y)
            if r is not None:
                zs.extend((r, x * y / r))  # n = 2, n = -2
            for z in zs:
                if z in allowed:
                    sums.add(x + y + z)
    t = sum(sums, Fraction(0))
    return t.numerator + t.denominator


def test_example():
    for k, expected in [(3, 4), (4, 31), (5, 296)]:
        b = solve(k)
        assert b == expected


def test_tema():
    b = solve(35)
    expected = 285196020571078987
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(35)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
