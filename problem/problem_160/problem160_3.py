MOD = 10**5


M2 = 2**5  # 32
M5 = 5**5  # 3125


def _count_factor(n, p):
    c = 0
    while n:
        n //= p
        c += n
    return c


def _factorial_without_5(n):
    """n! から因数 5 をすべて除いた数を 5^5 で割った余り"""
    # pre[r]: 1..r のうち 5 の倍数でない数の積 (mod 5^5)
    pre = [1] * (M5 + 1)
    for k in range(1, M5 + 1):
        pre[k] = pre[k - 1] * (k if k % 5 else 1) % M5
    full = pre[M5]
    r = 1
    while n:
        q, s = divmod(n, M5)
        r = r * pow(full, q, M5) * pre[s] % M5
        n //= 5  # 5 の倍数 5j は j (1..n//5) に対応する
    return r


def solve(N):
    e2 = _count_factor(N, 2)
    e5 = _count_factor(N, 5)  # 末尾の 0 の個数
    if e2 - e5 < 5:
        # N が小さく、2 の余りが 5 個未満のときは直接計算する
        x = 1
        for k in range(2, N + 1):
            x *= k
        return x // 10**e5 % MOD

    # 中国剰余定理で 2^5 と 5^5 の余りを組み合わせる
    # (1) N!/10^z は 2^(e2-e5) (>= 2^5) で割り切れるので、32 で割った余りは 0
    a2 = 0
    # (2) N!/10^z = (N!/5^z) / 2^z なので、2^z の逆元を掛ける
    a5 = _factorial_without_5(N) * pow(pow(2, e5, M5), -1, M5) % M5
    # x ≡ a2 (mod 32), x ≡ a5 (mod 3125)
    t = (a2 - a5) * pow(M5, -1, M2) % M2
    return (a5 + M5 * t) % MOD


def test_example():
    b = solve(9)
    expected = 36288
    assert b == expected
    b = solve(10)
    expected = 36288
    assert b == expected
    b = solve(20)
    expected = 17664
    assert b == expected


def test_tema():
    b = solve(1000000000000)
    expected = 16576
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
