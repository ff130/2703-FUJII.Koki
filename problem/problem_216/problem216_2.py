from itertools import compress
from math import isqrt


def _sqrt_mod(a, p):
    """奇素数 p で a が平方剰余のとき、x^2 ≡ a (mod p) の解を返す(チポラ法)。"""
    if p % 4 == 3:
        return pow(a, (p + 1) >> 2, p)
    # w = c^2 - a が非剰余となる c を探す
    c = 1
    while True:
        w = (c * c - a) % p
        if pow(w, (p - 1) >> 1, p) == p - 1:
            break
        c += 1
    # (c + √w)^((p+1)/2) を F_p(√w) 上で計算する
    x0, x1 = 1, 0
    y0, y1 = c, 1
    e = (p + 1) >> 1
    while e:
        if e & 1:
            x0, x1 = (x0 * y0 + x1 * y1 * w) % p, (x0 * y1 + x1 * y0) % p
        y0, y1 = (y0 * y0 + y1 * y1 * w) % p, (2 * y0 * y1) % p
        e >>= 1
    return x0


def solve(N=50000000):
    if N < 2:
        return 0
    # √t(N) 以下の素数を求める
    M = isqrt(2 * N * N - 1)
    is_p = bytearray([1]) * (M + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, isqrt(M) + 1):
        if is_p[i]:
            is_p[i * i :: i] = bytes((M - i * i) // i + 1)

    # composite[n] = 1 なら t(n) は合成数
    composite = bytearray(N + 1)
    for p in compress(range(M + 1), is_p):
        if p & 7 not in (1, 7):
            continue  # 2 が平方非剰余なら 2n^2 ≡ 1 は解を持たない
        r = _sqrt_mod((p + 1) >> 1, p)
        for s in (r, p - r):
            if 2 * s * s - 1 == p:
                s += p  # t(s) = p は素数なので除外しない
            if s <= N:
                composite[s::p] = b"\x01" * ((N - s) // p + 1)

    return (N - 1) - composite.count(1, 2)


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
