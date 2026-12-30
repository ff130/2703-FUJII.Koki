def solve(n):
    mod = 10**10
    total = 0
    for i in range(1, n + 1):
        total = (total + pow(i, i, mod)) % mod
    return total


def test_example():
    b = solve(10)
    expected = 405071317
    assert b == expected


def test_tema():
    b = solve(1000)
    expected = 9110846700
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
