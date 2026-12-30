from math import gcd, isqrt


def solve(N):
    # 原始直角三角形は a = m^2 - n^2, b = 2mn, c = m^2 + n^2
    # (m > n > 0, gcd(m, n) = 1, m と n の偶奇が異なる)で一意に表される。
    # c = k^2 が平方数なら (m, n, k) 自身も原始ピタゴラス数なので、
    # k = p^2 + q^2, {m, n} = {p^2 - q^2, 2pq}(p > q > 0, 互いに素, 偶奇が異なる)。
    # 面積 = mn(m^2 - n^2) が 84 (= lcm(6, 28)) の倍数でないものを数える。
    kmax = isqrt(N)
    count = 0
    p = 2
    while p * p + 1 <= kmax:
        pp = p * p
        q = 1 if p % 2 == 0 else 2
        while q < p and pp + q * q <= kmax:
            if gcd(p, q) == 1:
                u = pp - q * q
                v = 2 * p * q
                if (u * v * (u * u - v * v)) % 84 != 0:
                    count += 1
            q += 2
        p += 1
    return count


def test_example():
    for n in (25, 10000, 1000000):
        b = solve(n)
        expected = 0
        assert b == expected


def test_tema():
    b = solve(10**16)
    expected = 0
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10**16)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
