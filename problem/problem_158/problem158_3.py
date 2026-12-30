from math import comb


def count_one_ascent(n):
    # dp[a][j]: 長さ m の並びで、末尾の文字がそれまでの m 文字の中で j 番目(0 始まり)に小さく、
    #           左隣より後ろになった回数が a(0 または 1)であるものの数
    # 長さ m+1 にするとき、新しい末尾の順位を r とすると、
    # 直前の末尾の順位 j が r 未満なら「後ろになる」(回数 +1)、r 以上ならならない
    dp = [[1], [0]]  # m = 1
    for m in range(1, n):
        new = [[0] * (m + 1) for _ in range(2)]
        for a in range(2):
            prefix = [0]
            for v in dp[a]:
                prefix.append(prefix[-1] + v)
            total = prefix[-1]
            for r in range(m + 1):
                below = prefix[r]  # j < r の合計
                new[a][r] += total - below  # j >= r: 回数は変わらない
                if a + 1 < 2:
                    new[a + 1][r] += below  # j < r: 回数が 1 増える
        dp = new
    return sum(dp[1])


def solve(n):
    # 文字の選び方 C(26, n) × 後ろになる位置がちょうど1か所の並べ方
    return comb(26, n) * count_one_ascent(n)


def test_example():
    b = solve(3)
    expected = 10400
    assert b == expected


def test_tema():
    b = max(solve(n) for n in range(1, 27))
    expected = 409511334375
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = max(solve(n) for n in range(1, 27))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
