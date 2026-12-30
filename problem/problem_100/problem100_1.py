def solve(n):
    # 2b(b-1) = t(t-1) は x=2t-1, y=2b-1 で x^2 - 2y^2 = -1 (ペル型方程式) になる。
    # 解は (b, t) = (1, 1), (3, 4), (15, 21), (85, 120), ... と漸化式で生成できる。
    b, t = 1, 1
    while t <= n:
        b, t = 3 * b + 2 * t - 2, 4 * b + 3 * t - 3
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
