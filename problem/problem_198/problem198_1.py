from math import gcd, isqrt


def _count(r, m, lo, hi):
    """lo <= x <= hi かつ x ≡ r (mod m) となる整数 x の個数"""
    if lo > hi:
        return 0
    return (hi - r) // m - (lo - 1 - r) // m


def solve(c, n):
    # 曖昧数 = ファレイ隣接対 a/b < e/f(bf と ae の差が 1)の中点。既約分母は 2bf。
    # 隣接対を、分母の小さい側の端点 a/b(b <= sqrt(M))から数える。
    m = n // 2  # 2*b*f <= n
    # 分母が等しい隣接対は 0/1 と 1/1 だけ(中点 1/2、分母 2)
    total = 1 if (c < 2 and m >= 1) else 0
    for b in range(1, isqrt(m) + 1):
        hi = m // b
        if hi <= b:
            break
        # 中点は a/(2b) 以上なので、a/b < 2/c が必要
        for a in range(0, (2 * b) // c + 1):
            if gcd(a, b) != 1:
                continue
            inv = pow(a, -1, b) if b > 1 else 0
            # 左隣 e/f: a*f - b*e = 1 → f ≡ a^{-1} (mod b)、f > b
            # 中点 (2af-1)/(2bf) < 1/c ⇔ f*(2ca - 2b) < c
            if a >= 1:
                k = 2 * (c * a - b)
                fhi = hi if k <= 0 else min(hi, (c - 1) // k)
                total += _count(inv % b, b, b + 1, fhi)
            # 右隣 g/d: b*g - a*d = 1 → d ≡ -a^{-1} (mod b)、d > b
            # 中点 (2ad+1)/(2bd) < 1/c ⇔ d*(2b - 2ca) > c
            k = 2 * (b - c * a)
            if k > 0:
                lo = max(b + 1, c // k + 1)
                total += _count((-inv) % b, b, lo, hi)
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
