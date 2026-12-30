from math import isqrt


def _parity_count(lo, hi, p):
    """lo..hi の整数のうち、偶奇が p のものの個数"""
    if lo > hi:
        return 0
    if (lo - p) % 2:
        lo += 1
    return 0 if lo > hi else (hi - lo) // 2 + 1


def _band(r, lo, hi):
    """|x|+|y|<=r かつ lo <= x+y <= hi の格子点数(x=y 上の点は除く)
    u=x+y, v=x-y とすると |u|,|v|<=r で u,v の偶奇が一致する"""
    lo, hi = max(lo, -r), min(hi, r)
    total = _parity_count(lo, hi, r % 2) * (r + 1) + _parity_count(lo, hi, 1 - r % 2) * r
    return total - _parity_count(lo, hi, 0)  # v=0(x=y)の点を除く


def _circle_general(r):
    """(8x-r)^2 + (8y-r)^2 < 2r^2 の格子点数"""
    lim = 2 * r * r
    s = isqrt(lim)
    total = 0
    for x in range((r - s) // 8 - 1, (r + s) // 8 + 2):
        d = lim - (8 * x - r) ** 2
        if d <= 0:
            continue
        m = isqrt(d - 1)
        lo = -((m - r) // 8)
        hi = (r + m) // 8
        if hi >= lo:
            total += hi - lo + 1
    return total


def _circle_centered(n):
    """X^2 + Y^2 < n の格子点数(8方向の対称性を利用)"""
    a = isqrt((n - 1) // 2)
    s = 0
    for x in range(1, a + 1):
        s += isqrt(n - 1 - x * x)
    return 1 + 4 * isqrt(n - 1) + 4 * (2 * s - a * a)


def solve(r):
    # 角 O が鈍角: x+y < 0
    o_part = _band(r, -r, -1)
    # 角 C が鈍角: 2(x+y) > r
    c_part = _band(r, r // 2 + 1, r)
    # 角 B が鈍角: OC を直径とする円の内部(線分 OC 上の点を除く)
    if r % 8 == 0:
        q = r // 8
        circle = _circle_centered(2 * q * q)
    else:
        circle = _circle_general(r)
    b_part = circle - max(0, (r - 1) // 4)
    return o_part + c_part + b_part


def test_example():
    b = solve(4)
    expected = 24
    assert b == expected
    b = solve(8)
    expected = 100
    assert b == expected


def test_tema():
    b = solve(1000000000)
    expected = 1598174770174689458
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
