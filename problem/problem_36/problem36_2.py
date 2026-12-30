def solve(n):
    total = 0
    # 2進の回文は末尾が先頭と同じ1なので、奇数だけを調べればよい
    for x in range(1, n, 2):
        d = str(x)
        if d == d[::-1]:
            b = bin(x)[2:]
            if b == b[::-1]:
                total += x
    return total


def test_example():
    b = solve(10)
    expected = 25
    assert b == expected
    b = solve(1000)
    expected = 1772
    assert b == expected
    b = solve(10000)
    expected = 18228
    assert b == expected


def test_tema():
    b = solve(10**6)
    expected = 872187
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10**6)  # 本題の引数
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
