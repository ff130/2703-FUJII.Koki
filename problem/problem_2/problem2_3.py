def solve(n):
    total = 0
    a, b = 1, 2
    while a <= n:
        if a % 2 == 0:
            total += a
        a, b = b, a + b
    return total


def test_example():
    b = solve(10)
    expected = 10
    assert b == expected
    b = solve(89)
    expected = 44
    assert b == expected
    b = solve(1000)
    expected = 798
    assert b == expected


def test_tema():
    b = solve(4000000)
    expected = 4613732
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(4000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
