def solve(K=12000):
    # 2 以上の因数の組(積 p、和 s、個数 c)に 1 を p - s 個足すと、
    # 大きさ k = p - s + c の積和数 p が得られる。
    # k に対しては 2,k,1...1 で 2k が作れるので、最小積和数は 2k 以下。
    limit = 2 * K
    best = [limit + 1] * (K + 1)

    def dfs(p, s, c, start):
        k = p - s + c
        if c >= 2 and k <= K and p < best[k]:
            best[k] = p
        f = start
        while p * f <= limit:
            dfs(p * f, s + f, c + 1, f)
            f += 1

    dfs(1, 0, 0, 2)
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
