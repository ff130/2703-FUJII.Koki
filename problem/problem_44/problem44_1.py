def solve(N=10000):
    """1 ≤ j < k ≤ N で、和と差がともに五角数となる組の差 D の最小値を返す(無ければ 0)。"""
    pent = [n * (3 * n - 1) // 2 for n in range(N + 1)]
    # 和の最大値 2*P_N まで含む五角数の集合
    limit = 2 * pent[N]
    pset = set()
    n = 1
    while True:
        p = n * (3 * n - 1) // 2
        if p > limit:
            break
        pset.add(p)
        n += 1

    best = 0
    for k in range(2, N + 1):
        pk = pent[k]
        # 隣り合う差 P_k - P_{k-1} = 3k-2 が最小の差。これが best 以上なら以降は改善しない
        if best and 3 * k - 2 >= best:
            break
        for j in range(k - 1, 0, -1):
            d = pk - pent[j]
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
