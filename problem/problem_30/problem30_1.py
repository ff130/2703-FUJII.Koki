def solve(p):
    powers = [d**p for d in range(10)]

    # k 桁の数の「各桁の p 乗の和」は最大 k * 9^p。
    # 10^(k-1) > k * 9^p となる k 以上の桁数では一致し得ないので、
    # 上限は (k - 1) * 9^p で十分。
    k = 1
    while 10 ** (k - 1) <= k * powers[9]:
        k += 1
    upper = (k - 1) * powers[9]

    total = 0
    for x in range(2, upper + 1):
        s = 0
        n = x
        while n:
            n, r = divmod(n, 10)
            s += powers[r]
        if s == x:
            total += x
    return total


def test_example():
    b = solve(4)
    expected = 19316
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 443839
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
