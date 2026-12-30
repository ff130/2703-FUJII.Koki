from math import isqrt


def _count_parity(lo, hi, p):
    """lo 以上 hi 以下で、2 で割った余りが p の整数の個数"""
    if lo > hi:
        return 0
    first = lo if (lo - p) % 2 == 0 else lo + 1
    if first > hi:
        return 0
    return (hi - first) // 2 + 1


def _count_band(r, lo, hi):
    """|x|+|y| <= r の格子点のうち lo <= x+y <= hi のものの個数
    u = x+y, v = x-y と置くと |u|<=r, |v|<=r, u と v の偶奇が一致"""
    lo = max(lo, -r)
    hi = min(hi, r)
    same = _count_parity(lo, hi, r % 2)
    diff = _count_parity(lo, hi, (r + 1) % 2)
    return same * (r + 1) + diff * r


def _count_circle_general(r):
    """(8x-r)^2 + (8y-r)^2 < 2r^2 を満たす格子点の個数(一般の r)"""
    limit = 2 * r * r
    total = 0
    x_lo = (r - isqrt(limit)) // 8 - 1
    x_hi = (r + isqrt(limit)) // 8 + 1
    for x in range(x_lo, x_hi + 1):
        d = limit - (8 * x - r) ** 2
        if d <= 0:
            continue
        m = isqrt(d - 1)  # |8y - r| <= m
        lo = -((m - r) // 8)  # ceil((r - m) / 8)
        hi = (r + m) // 8
        if hi >= lo:
            total += hi - lo + 1
    return total


def _count_circle_centered(n):
    """X^2 + Y^2 < n を満たす格子点の個数(中心が格子点の円)"""
    axis = isqrt(n - 1)  # 正の X 軸上の点の数
    a = isqrt((n - 1) // 2)  # 2a^2 < n を満たす最大の a
    s = 0
    for x in range(1, a + 1):
        s += isqrt(n - 1 - x * x)
    quadrant = 2 * s - a * a  # X>=1, Y>=1 の部分
    return 1 + 4 * axis + 4 * quadrant


def solve(r):
    # 角 O が鈍角: x + y < 0(直線 x = y 上の点を除く)
    o_part = _count_band(r, -r, -1) - _count_parity(-r, -1, 0)
    # 角 C が鈍角: x + y > r/2(直線 x = y 上の点を除く)
    k = r // 2 + 1
    c_part = _count_band(r, k, r) - _count_parity(k, r, 0)
    # 角 B が鈍角: OC を直径とする円の内部(線分 OC 上の点を除く)
    if r % 8 == 0:
        q = r // 8
        circle = _count_circle_centered(2 * q * q)
    else:
        circle = _count_circle_general(r)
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
