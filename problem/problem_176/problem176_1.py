"""問題176: ちょうど 47547 個の直角三角形の隣辺となる最小の整数

n^2 = (b - a)(b + a) と書けるので、(b - a, b + a) を偶奇が等しい因数の組として数える。
n = 2^k * m (m は奇数, m = Π p^e) とすると、
  - k = 0 のとき: 個数 = (Π(2e+1) - 1) / 2
  - k >= 1 のとき: 個数 = ((2k-1) Π(2e+1) - 1) / 2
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
    prod = 1
    for e in f.values():
        prod *= 2 * e + 1
    if k >= 1:
        prod *= 2 * k - 1
    return (prod - 1) // 2


def min_with_product(t, primes, idx=0, max_factor=None):
    """Π(2e_i+1) = t となる指数を primes[idx:] に降順で割り当てた最小値"""
    if t == 1:
        return 1
    if idx >= len(primes):
        return None
    if max_factor is None:
        max_factor = t
    best = None
    p = primes[idx]
    for d in range(3, min(t, max_factor) + 1, 2):
        if t % d:
            continue
        rest = min_with_product(t // d, primes, idx + 1, d)
        if rest is None:
            continue
        cand = p ** ((d - 1) // 2) * rest
        if best is None or cand < best:
            best = cand
    return best


def smallest(count):
    """solve(n) == count となる最小の n"""
    t = 2 * count + 1
    best = min_with_product(t, ODD_PRIMES)  # 奇数の n(3 から割り当て)
    for d in range(1, t + 1, 2):  # 偶数の n: 2k-1 = d
        if t % d:
            continue
        k = (d + 1) // 2
        rest = min_with_product(t // d, ODD_PRIMES)
        if rest is None:
            continue
        cand = 2 ** k * rest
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
