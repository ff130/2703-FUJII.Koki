def solve(n):
    # 同じ桁数の整数のまとまりを順に飛ばし、n 番目の数字がある整数を特定する
    digits, count, first = 1, 9, 1
    while n > digits * count:
        n -= digits * count
        digits += 1
        count *= 10
        first *= 10
    q, r = divmod(n - 1, digits)
    number = first + q
    # 整数 number の左から r 番目(0始まり)の数字を算術で取り出す
    return number // 10 ** (digits - 1 - r) % 10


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
