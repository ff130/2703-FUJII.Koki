def solve(n):
    # 2b(b-1) = t(t-1) を x = 2t-1, y = 2b-1 と置くと x^2 - 2y^2 = -1。
    # (x + y√2) に (3 + 2√2) を掛けると次の解が得られる。
    x, y = 1, 1
    while (x + 1) // 2 <= n:
        x, y = 3 * x + 4 * y, 2 * x + 3 * y
    return (y + 1) // 2


def test_example():
    b = solve(20)
    expected = 15
    assert b == expected

    b = solve(21)
    expected = 85
    assert b == expected


def test_tema():
    b = solve(10**12)
    expected = 756872327473
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10**12)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
