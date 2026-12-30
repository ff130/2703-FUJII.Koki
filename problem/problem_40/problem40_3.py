def solve(n):
    # k 桁の整数は 9 * 10**(k-1) 個あり、合計 k * 9 * 10**(k-1) 文字を占める
    k = 1
    while n > k * 9 * 10 ** (k - 1):
        n -= k * 9 * 10 ** (k - 1)
        k += 1
    q, r = divmod(n - 1, k)
    number = 10 ** (k - 1) + q
    return int(str(number)[r])


def test_example():
    b = solve(12)
    expected = 1
    assert b == expected


def test_tema():
    b = 1
    for k in range(7):
        b *= solve(10**k)
    expected = 210
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = 1
    for k in range(7):
        answer *= solve(10**k)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
