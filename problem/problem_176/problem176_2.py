"""問題176: ちょうど 47547 個の整数辺直角三角形の隣辺となる最小の整数

n^2 = (b - a)(b + a) より、偶奇のそろった因数の組 (b - a, b + a) を数える。
n = 2^k * Π p^e(p は奇素数)とすると
  - k = 0: 個数 = (Π(2e+1) - 1) / 2
  - k >= 1: 個数 = ((2k-1) Π(2e+1) - 1) / 2
"""

ODD_PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]


def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def solve(n):
    """n を隣辺に持つ整数辺の直角三角形の個数"""
    f = factorize(n)
    k = f.pop(2, 0)
    prod = 2 * k - 1 if k >= 1 else 1
    for e in f.values():
        prod *= 2 * e + 1
    return (prod - 1) // 2


def min_odd_part(t, idx=0, max_factor=None):
    """Π(2e_i+1) = t を満たす、奇素数だけからなる最小の数"""
    if t == 1:
        return 1
    if idx >= len(ODD_PRIMES):
        return None
    if max_factor is None:
        max_factor = t
    p = ODD_PRIMES[idx]
    best = None
    for d in range(3, min(t, max_factor) + 1, 2):
        if t % d:
            continue
        rest = min_odd_part(t // d, idx + 1, d)
        if rest is None:
            continue
        cand = p ** ((d - 1) // 2) * rest
        if best is None or cand < best:
            best = cand
    return best


def smallest(count):
    """solve(n) == count となる最小の n"""
    t = 2 * count + 1
    best = min_odd_part(t)  # n が奇数の場合
    for d in range(1, t + 1, 2):  # n が偶数の場合: 2k - 1 = d
        if t % d:
            continue
        rest = min_odd_part(t // d)
        if rest is None:
            continue
        cand = 2 ** ((d + 1) // 2) * rest
        if best is None or cand < best:
            best = cand
    return best


def test_example():
    b = solve(12)
    expected = 4
    assert b == expected


def test_tema():
    b = smallest(47547)
    expected = 96818198400000
    assert b == expected
    assert solve(b) == 47547


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = smallest(47547)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
