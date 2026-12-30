def solve(n):
    # dp[a][b]: 末尾2桁が a, b である並びの個数
    if n == 1:
        return 9
    dp = [[1 if a > 0 else 0 for b in range(10)] for a in range(10)]
    for _ in range(n - 2):
        nxt = [[0] * 10 for _ in range(10)]
        for a in range(10):
            for b in range(10):
                cnt = dp[a][b]
                if cnt == 0:
                    continue
                for c in range(10 - a - b):
                    nxt[b][c] += cnt
        dp = nxt
    return sum(map(sum, dp))


def test_example():
    for n, expected in [(3, 165), (4, 990), (5, 5445)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(20)
    expected = 378158756814587
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(20)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
