def solve(p):
    powers = [d**p for d in range(10)]

    # k 桁の数の各桁の p 乗の和は最大 k * 9^p。
    # 10^(k-1) > k * 9^p となる桁数では一致し得ないので、width = k - 1 桁まで考える。
    k = 1
    while 10 ** (k - 1) <= k * powers[9]:
        k += 1
    width = k - 1
    limit = 10**width

    # 各数字 d を何個使うか(counts[d])を、9 から 0 へ順に再帰で決める。
    # 0 の個数は残りの桁数で決まる(先頭の 0 埋め)ので、数と個数の組は1対1に対応する。
    counts = [0] * 10
    total = 0

    def matches(s):
        # s を width 桁に 0 埋めしたときの各数字の個数が counts と一致するか
        c = [0] * 10
        n = s
        for _ in range(width):
            n, r = divmod(n, 10)
            c[r] += 1
        return c == counts

    def dfs(d, remaining, s):
        nonlocal total
        if d == 0:
            counts[0] = remaining
            if 1 < s < limit and matches(s):
                total += s
            counts[0] = 0
            return
        for m in range(remaining + 1):
            counts[d] = m
            dfs(d - 1, remaining - m, s + m * powers[d])
        counts[d] = 0

    dfs(9, width, 0)
    return total


def test_example():
    b = solve(4)
    expected = 19316
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 443839
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
