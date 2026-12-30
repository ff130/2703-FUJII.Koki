def solve(n):
    # ways[s] = 使える数 1〜a で合計 s を作る方法の数 W(a, s)
    # W(a, s) = W(a-1, s) + W(a, s-a)、W(a, 0) = 1
    ways = [1] + [0] * n
    for a in range(1, n):  # 2つ以上の和なので n 自身は使わない
        for s in range(a, n + 1):
            ways[s] += ways[s - a]
    return ways[n]


def test_example():
    b = solve(5)
    expected = 6
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 190569291
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
