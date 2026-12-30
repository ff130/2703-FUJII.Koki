def solve(K=12000):
    # 2 以上の因数を広義単調増加で並べた組(積 p、和 s、個数 c)を列挙する。
    # 不足分 p - s を 1 で埋めれば、大きさ k = p - s + c の積和数 p になる。
    # 組 (2, k, 1, ..., 1) より最小積和数は 2k 以下なので、積は 2K までで十分。
    limit = 2 * K
    best = [limit + 1] * (K + 1)
    stack = [(1, 0, 0, 2)]
    while stack:
        p, s, c, start = stack.pop()
        if c >= 2:
            k = p - s + c
            if k <= K and p < best[k]:
                best[k] = p
        f = start
        while p * f <= limit:
            stack.append((p * f, s + f, c + 1, f))
            f += 1
    return sum(set(best[2:]))


def test_example():
    b = solve(6)
    expected = 30
    assert b == expected
    b = solve(12)
    expected = 61
    assert b == expected


def test_tema():
    b = solve(12000)
    expected = 7587457
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(12000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
