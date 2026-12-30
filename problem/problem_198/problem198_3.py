from math import gcd, isqrt


def _count_mod(r, m, lo, hi):
    """lo <= t <= hi かつ t ≡ r (mod m) となる整数 t の個数"""
    if lo > hi:
        return 0
    return (hi - r) // m - (lo - 1 - r) // m


def solve(c, n):
    # 曖昧数 = ファレイ隣接対の中点。隣接対の分母を b, f とすると、
    # 中点の既約分母は 2bf。条件: 2bf <= n かつ 中点 < 1/c。
    lim = n // 2
    # 分母が等しい隣接対は 0/1 と 1/1 だけ(中点 1/2)
    total = 1 if (c < 2 and lim >= 1) else 0
    # 残りは分母の小さい側の端点 a/b から数える(b < f、b*f <= lim)
    for b in range(1, isqrt(lim) + 1):
        fmax = lim // b
        if fmax <= b:
            break
        # 中点 >= a/(2b) なので a < 2b/c が必要
        for a in range(0, 2 * b // c + 1):
            if gcd(a, b) != 1:
                continue
            ia = pow(a, -1, b) if b > 1 else 0
            # 左隣 e/f(a*f - b*e = 1): f ≡ a^{-1} (mod b)
            # 中点 (2af - 1)/(2bf) < 1/c ⇔ 2f(ca - b) < c
            if a >= 1:
                k = 2 * (c * a - b)
                hi = fmax if k <= 0 else min(fmax, (c - 1) // k)
                total += _count_mod(ia, b, b + 1, hi)
            # 右隣 g/f(b*g - a*f = 1): f ≡ -a^{-1} (mod b)
            # 中点 (2af + 1)/(2bf) < 1/c ⇔ 2f(b - ca) > c
            k = 2 * (b - c * a)
            if k > 0:
                lo = max(b + 1, c // k + 1)
                total += _count_mod((-ia) % b, b, lo, fmax)
    return total


def test_example():
    b = solve(1, 50)
    expected = 69
    assert b == expected
    b = solve(10, 500)
    expected = 253
    assert b == expected
    b = solve(100, 3000)
    expected = 1450
    assert b == expected


def test_tema():
    b = solve(100, 10**8)
    expected = 52374425
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100, 10**8)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
