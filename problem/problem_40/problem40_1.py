def solve(n):
    # 桁数 digits の数の塊(count 個、先頭 start)を飛ばしながら位置を特定する
    digits, count, start = 1, 9, 1
    while n > digits * count:
        n -= digits * count
        digits += 1
        count *= 10
        start *= 10
    number = start + (n - 1) // digits
    return int(str(number)[(n - 1) % digits])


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
