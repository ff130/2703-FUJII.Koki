from itertools import compress
from math import isqrt


def _sqrt_mod(a, p):
    """奇素数 p と平方剰余 a に対し、x^2 ≡ a (mod p) の解を返す(Tonelli-Shanks 法)。"""
    if p & 3 == 3:
        return pow(a, (p + 1) >> 2, p)
    q = p - 1
    s = (q & -q).bit_length() - 1
    q >>= s
    z = 3
    while pow(z, (p - 1) >> 1, p) != p - 1:
        z += 2
    c = pow(z, q, p)
    t = pow(a, q, p)
    x = pow(a, (q + 1) >> 1, p)
    m = s
    while t != 1:
        i, u = 1, t * t % p
        while u != 1:
            u = u * u % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        c = b * b % p
        t = t * c % p
        x = x * b % p
        m = i
    return x


def solve(N=50000000):
    if N < 2:
        return 0
    # 合成数の t(n) は √t(N) 以下の素因数をもつので、そこまでの素数を求める
    M = isqrt(2 * N * N - 1)
    prime = bytearray([1]) * (M + 1)
    prime[0] = prime[1] = 0
    for i in range(2, isqrt(M) + 1):
        if prime[i]:
            prime[i * i :: i] = bytes((M - i * i) // i + 1)

    bad = bytearray(N + 1)  # bad[n] = 1 なら t(n) は合成数
    one = b"\x01"
    for p in compress(range(M + 1), prime):
        if p & 7 != 1 and p & 7 != 7:
            continue  # 2n^2 ≡ 1 (mod p) は p ≡ ±1 (mod 8) のときだけ解をもつ
        r = _sqrt_mod((p + 1) >> 1, p)
        for s in (r, p - r):
            if 2 * s * s - 1 == p:
                s += p  # t(s) = p そのものは素数
            if s <= N:
                bad[s::p] = one * ((N - s) // p + 1)

    return (N - 1) - bad.count(1, 2)


def test_example():
    b = solve(9)
    expected = 6
    assert b == expected
    b = solve(10000)
    expected = 2202
    assert b == expected


def test_tema():
    b = solve(50000000)
    expected = 5437849
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(50000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
