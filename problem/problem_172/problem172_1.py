from math import comb


def _count(length, caps):
    """長さ length の数字列で、数字 d の出現回数が caps[d] 以下のものの個数。"""
    # dp[k]: これまでの数字で k 個の位置を埋めた並べ方の数
    dp = [0] * (length + 1)
    dp[0] = 1
    for cap in caps:
        new = [0] * (length + 1)
        for used, ways in enumerate(dp):
            if ways == 0:
                continue
            for c in range(min(cap, length - used) + 1):
                new[used + c] += ways * comb(length - used, c)
        dp = new
    return dp[length]


def solve(n=18):
    # 先頭の数字 d(1〜9)を固定し、残り n-1 桁で d は 2 回まで、他は 3 回まで
    caps = [3] * 9 + [2]
    return 9 * _count(n - 1, caps)


def test_example():
    for n, expected in [(4, 8991), (5, 89586), (6, 888570)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(18)
    expected = 227485267000992000
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(18)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
