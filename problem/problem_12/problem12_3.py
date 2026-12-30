def divisor_counts(limit):
    """0..limit の各整数の約数の個数を、倍数をたどるふるいで求める。"""
    d = [0] * (limit + 1)
    for i in range(1, limit + 1):
        for j in range(i, limit + 1, i):
            d[j] += 1
    return d


def solve(k):
    # T(n) = n(n+1)/2。n と n+1 は互いに素なので、偶数側を 2 で割った
    # 2 つの因子の約数の個数の積が T(n) の約数の個数になる。
    # 必要な範囲の約数の個数をふるいで前計算し、足りなければ範囲を倍にする
    limit = 1024
    while True:
        d = divisor_counts(limit + 1)
        for n in range(1, limit + 1):
            if n % 2 == 0:
                c = d[n // 2] * d[n + 1]
            else:
                c = d[n] * d[(n + 1) // 2]
            if c > k:
                return n * (n + 1) // 2
        limit *= 2


def test_example():
    b = solve(5)
    expected = 28
    assert b == expected


def test_tema():
    b = solve(500)
    expected = 76576500
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(500)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
