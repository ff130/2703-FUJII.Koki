def solve(n, k):
    """1 以上 n 以下の整数を (rad, 整数) の順に並べたときの k 番目の整数を返す。"""
    rad = [1] * (n + 1)
    for p in range(2, n + 1):
        if rad[p] == 1:  # より小さい素数で割り切れないので p は素数
            for m in range(p, n + 1, p):
                rad[m] *= p
    # 安定ソートなので、rad が同じ整数は元の昇順のまま並ぶ
    return sorted(range(1, n + 1), key=rad.__getitem__)[k - 1]


def test_example():
    for n, k, expected in [
        (10, 4, 8),
        (10, 6, 9),
        (10, 3, 4),
        (10, 5, 3),
        (10, 10, 10),
    ]:
        b = solve(n, k)
        assert b == expected


def test_tema():
    b = solve(100000, 10000)
    expected = 21417
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100000, 10000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
