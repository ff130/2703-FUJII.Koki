def count_divisors(m):
    """素因数分解から約数の個数を求める。"""
    count = 1
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        count *= e + 1
        p += 1 if p == 2 else 2
    if m > 1:
        count *= 2
    return count


def solve(k):
    # T(n) = n(n+1)/2。n と n+1 は互いに素なので、
    # 偶数側を 2 で割った 2 つの因子の約数の個数の積が T(n) の約数の個数になる
    n = 1
    prev = count_divisors(1)  # n の(必要なら 2 で割った)約数の個数
    while True:
        nxt = n + 1
        d_next = count_divisors(nxt // 2 if nxt % 2 == 0 else nxt)
        if prev * d_next > k:
            return n * (n + 1) // 2
        prev = d_next
        n += 1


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
