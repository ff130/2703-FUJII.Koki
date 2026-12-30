def solve(n):
    best = 0
    for a in range(1, n):
        p = 1
        for _ in range(1, n):
            p *= a
            s = 0
            for ch in str(p):
                s += ord(ch) - 48
            if s > best:
                best = s
    return best


def test_example():
    b = solve(3)
    expected = 4
    assert b == expected
    b = solve(5)
    expected = 13
    assert b == expected
    b = solve(10)
    expected = 45
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 972
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
