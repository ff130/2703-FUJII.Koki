def solve(N=10000):
    """1 ≤ j < k ≤ N で、和と差がともに五角数となる組の差 D の最小値を返す(無ければ 0)。"""
    pent = [n * (3 * n - 1) // 2 for n in range(N + 1)]
    # 和は最大 2*P_N。そこまでの五角数を集合にして、判定を O(1) にする
    limit = 2 * pent[N]
    pset = set()
    n = 1
    p = 1
    while p <= limit:
        pset.add(p)
        n += 1
        p = n * (3 * n - 1) // 2

    best = 0
    for k in range(2, N + 1):
        # k での最小の差は P_k - P_{k-1} = 3k-2。これ以上 k を増やしても改善しない
        if best and 3 * k - 2 >= best:
            break
        pk = pent[k]
        for j in range(k - 1, 0, -1):
            d = pk - pent[j]  # j を減らすと d は増える
            if best and d >= best:
                break
            if d in pset and pk + pent[j] in pset:
                best = d
    return best


def test_example():
    b = solve(10)
    expected = 0
    assert b == expected
    b = solve(2166)
    expected = 0
    assert b == expected
    b = solve(3000)
    expected = 5482660
    assert b == expected


def test_tema():
    b = solve(10000)
    expected = 5482660
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
