import math


def gap(R, a, b):
    # 隣り合う球を互いに反対側の壁に接させたときの、中心の軸方向の距離
    return math.sqrt((a + b) ** 2 - (2 * R - a - b) ** 2)


def solve(R, lo, hi):
    rs = list(range(lo, hi + 1))
    n = len(rs)
    if n == 1:
        return round(2 * rs[0] * 1000)
    # 最小の球から始め、小さい順に鎖の左端か右端へ付け足す(谷型の並び)
    # dp[(i, j)]: 左端が rs[i]、右端が rs[j] のときの、隣接する中心間距離の和の最小
    dp = {(0, 0): 0.0}
    for k in range(1, n):
        nxt = {}
        for (i, j), v in dp.items():
            for key, add in (((k, j), gap(R, rs[k], rs[i])),
                             ((i, k), gap(R, rs[j], rs[k]))):
                if key not in nxt or v + add < nxt[key]:
                    nxt[key] = v + add
        dp = nxt
    best = min(v + rs[i] + rs[j] for (i, j), v in dp.items())
    return round(best * 1000)


def test_example():
    b = solve(50, 30, 35)
    expected = 334378
    assert b == expected
    b = solve(50, 44, 50)
    expected = 656116
    assert b == expected
    b = solve(20, 11, 17)
    expected = 172856
    assert b == expected


def test_tema():
    b = solve(50, 30, 50)
    expected = 1590933
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(50, 30, 50)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
