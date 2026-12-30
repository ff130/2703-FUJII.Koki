from fractions import Fraction
from math import isqrt


def _rational_sqrt(q):
    """q が有理数の平方なら平方根を、そうでなければ None を返す。"""
    p, r = q.numerator, q.denominator
    sp, sr = isqrt(p), isqrt(r)
    if sp * sp == p and sr * sr == r:
        return Fraction(sp, sr)
    return None


def solve(k=35):
    # f_n(x,y,z) = (x+y+z)(x^n + y^n - z^n) と因数分解できる。
    # x+y+z > 0 なので x^n + y^n = z^n が必要。フェルマーの最終定理より
    # 正の有理数解をもつ整数 n は 1, 2, -1, -2 のみ(n = 0 は 2 = 1 で不成立)。
    vals = sorted({Fraction(a, b) for b in range(2, k + 1) for a in range(1, b)})
    valset = set(vals)
    sums = set()
    for i, x in enumerate(vals):
        for y in vals[i:]:
            candidates = []
            # n = 1
            candidates.append(x + y)
            # n = -1
            candidates.append(x * y / (x + y))
            # n = 2 と n = -2
            r = _rational_sqrt(x * x + y * y)
            if r is not None:
                candidates.append(r)
                candidates.append(x * y / r)
            for z in candidates:
                if z in valset:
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
