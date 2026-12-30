def solve(n):
    f = 1
    for k in range(2, n + 1):
        f *= k
    total = 0
    while f:
        f, d = divmod(f, 10)
        total += d
    return total


def test_example():
    b = solve(10)
    expected = 27
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 648
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
