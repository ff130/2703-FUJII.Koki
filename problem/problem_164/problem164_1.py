def solve(n):
    # 状態: 直前2桁 (a, b) ごとの並びの個数
    if n == 1:
        return 9
    dp = {(a, b): 1 for a in range(1, 10) for b in range(10)}
    for _ in range(n - 2):
        nxt = {}
        for (a, b), cnt in dp.items():
            for c in range(10 - a - b):
                nxt[(b, c)] = nxt.get((b, c), 0) + cnt
        dp = nxt
    return sum(dp.values())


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
