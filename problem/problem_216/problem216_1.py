from itertools import compress
from math import isqrt


def _sqrt_mod(a, p):
    """奇素数 p で a が平方剰余のとき、x^2 ≡ a (mod p) の解 x を返す(Tonelli-Shanks)。"""
    if p % 4 == 3:
        return pow(a, (p + 1) >> 2, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 3
    while pow(z, (p - 1) >> 1, p) != p - 1:
        z += 2
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) >> 1, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r


def solve(N=50000000):
    if N < 2:
        return 0
    # t(n) の最大値の平方根までの素数を、エラトステネスのふるいで求める
    M = isqrt(2 * N * N - 1)
    sieve = bytearray([1]) * (M + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, isqrt(M) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, M + 1, i)))

    # comp[n] = 1 なら t(n) は合成数
    comp = bytearray(N + 1)
    for p in compress(range(M + 1), sieve):
        # 2n^2 ≡ 1 (mod p) が解を持つのは p ≡ ±1 (mod 8) のときだけ
        if p % 8 not in (1, 7):
            continue
        r = _sqrt_mod((p + 1) >> 1, p)  # n^2 ≡ 1/2 (mod p)
        for s in (r, p - r):
            if 2 * s * s - 1 == p:
                s += p  # t(s) = p 自身は素数なので除く
            if s <= N:
                comp[s::p] = b"\x01" * ((N - s) // p + 1)

    return (N - 1) - comp.count(1, 2)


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
