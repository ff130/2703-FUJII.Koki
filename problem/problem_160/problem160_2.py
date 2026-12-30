MOD = 10**5


def solve(N):
    # pre[r]: 1..r のうち 10 と互いに素な数の積 (mod 10^5)
    pre = [1] * (MOD + 1)
    acc = 1
    for k in range(1, MOD + 1):
        if k % 2 and k % 5:
            acc = acc * k % MOD
        pre[k] = acc
    full = pre[MOD]

    def coprime(n):
        q, r = divmod(n, MOD)
        return pow(full, q, MOD) * pre[r] % MOD

    def odd_part(n):
        # 1..n の奇数から因数 5 をすべて除いたものの積
        # 奇数の 5 の倍数 5j は j が n//5 以下の奇数に対応する
        r = 1
        while n:
            r = r * coprime(n) % MOD
            n //= 5
        return r

    # 1..n から因数 2 と 5 をすべて除いたものの積
    # 偶数 2j は j (1..n//2) に対応するので、奇数部分と n//2 の再帰に分かれる
    d = 1
    n = N
    e2 = e5 = 0
    while n:
        d = d * odd_part(n) % MOD
        n //= 2
        e2 += n
    n = N
    while n:
        n //= 5
        e5 += n  # 末尾の 0 の個数

    return d * pow(2, e2 - e5, MOD) % MOD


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
