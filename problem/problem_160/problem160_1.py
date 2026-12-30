MOD = 10**5


def _prefix_coprime_products():
    """pre[r] = 1 以上 r 以下で 10 と互いに素な整数の積 (mod 10^5)"""
    pre = [1] * (MOD + 1)
    acc = 1
    for k in range(1, MOD + 1):
        if k % 2 and k % 5:
            acc = acc * k % MOD
        pre[k] = acc
    return pre


def _count_factor(n, p):
    """n! に含まれる素因数 p の個数"""
    c = 0
    while n:
        n //= p
        c += n
    return c


def solve(N):
    pre = _prefix_coprime_products()
    full = pre[MOD]  # 1 周期 (10^5 個) 分の積

    def coprime_product(n):
        # 1..n のうち 10 と互いに素な数の積 (mod 10^5)
        q, r = divmod(n, MOD)
        return pow(full, q, MOD) * pre[r] % MOD

    # N! から因数 2 と 5 をすべて除いた積:
    # k = 2^a * 5^b * m (m は 10 と互いに素) と分解し、(a, b) ごとに m の積をとる
    result = 1
    p2 = 1
    while p2 <= N:
        p = p2
        while p <= N:
            result = result * coprime_product(N // p) % MOD
            p *= 5
        p2 *= 2

    e2 = _count_factor(N, 2)
    e5 = _count_factor(N, 5)  # = 末尾の 0 の個数
    return result * pow(2, e2 - e5, MOD) % MOD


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
