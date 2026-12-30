def solve(D):
    # n = 10a + d (L 桁)、右循環 = d*10^(L-1) + a = k*n
    # => a*(10k - 1) = d*(10^(L-1) - k)
    total = 0
    for L in range(2, D + 1):
        p = 10 ** (L - 1)
        lo = 10 ** (L - 2)  # a は L-1 桁ちょうど(先頭が 0 でない)
        for d in range(1, 10):
            for k in range(1, 10):
                num = d * (p - k)
                if num % (10 * k - 1):
                    continue
                a = num // (10 * k - 1)
                if lo <= a < p:
                    total += 10 * a + d
    return total % 10**5


def test_example():
    b = solve(2)
    expected = 495
    assert b == expected
    b = solve(4)
    expected = 55485
    assert b == expected
    b = solve(6)
    expected = 98331
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 59206
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
