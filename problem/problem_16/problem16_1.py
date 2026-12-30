def solve(n):
    value = 2**n
    total = 0
    while value:
        value, digit = divmod(value, 10)
        total += digit
    return total


def test_example():
    b = solve(15)
    expected = 26
    assert b == expected


def test_tema():
    b = solve(1000)
    expected = 1366
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
