def solve(n):
    """10^n 未満のパンデジタルなステップ数の個数を返す。

    dp[d][mask]: 最後の数字が d、現れた数字の集合が mask である数の個数。
    桁を1つずつ伸ばし、各桁数で mask が全数字になったものを合計する。
    """
    full = (1 << 10) - 1
    dp = [[0] * (full + 1) for _ in range(10)]
    for d in range(1, 10):  # 先頭は 0 以外
        dp[d][1 << d] = 1
    total = 0
    for _ in range(2, n + 1):
        ndp = [[0] * (full + 1) for _ in range(10)]
        for d in range(10):
            row = dp[d]
            for mask in range(full + 1):
                c = row[mask]
                if c == 0:
                    continue
                if d > 0:
                    ndp[d - 1][mask | (1 << (d - 1))] += c
                if d < 9:
                    ndp[d + 1][mask | (1 << (d + 1))] += c
        dp = ndp
        total += sum(dp[d][full] for d in range(10))
    return total


def test_example():
    for arg, expected in [(10, 1), (11, 4), (12, 18)]:
        b = solve(arg)
        assert b == expected


def test_tema():
    b = solve(40)
    expected = 126461847755
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(40)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
