def solve(n):
    # 2b(b-1) = t(t-1) の解の列は、b も t も同じ2階漸化式
    #   a(k+1) = 6 a(k) - a(k-1) - 2
    # を満たす(b: 1, 3, 15, 85, ...  t: 1, 4, 21, 120, ...)。
    b_prev, b = 1, 3
    t_prev, t = 1, 4
    while t <= n:
        b_prev, b = b, 6 * b - b_prev - 2
        t_prev, t = t, 6 * t - t_prev - 2
    return b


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
