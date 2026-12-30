import math
from functools import lru_cache


def solve(R, lo, hi):
    rs = list(range(lo, hi + 1))
    n = len(rs)

    def gap(a, b):
        # 交互に反対側の壁へ寄せた、隣り合う球の中心の軸方向の差
        return math.sqrt((a + b) ** 2 - (2 * R - a - b) ** 2)

    @lru_cache(maxsize=None)
    def f(i, j):
        # 鎖は rs[0..k] (k = max(i, j)) からなり、左端 rs[i]、右端 rs[j]。
        # 残りの球を大きい順に外側へ付け足すときの、残りの長さの最小
        k = max(i, j)
        if k == n - 1:
            return rs[i] + rs[j]
        m = k + 1
        return min(gap(rs[i], rs[m]) + f(m, j),
                   gap(rs[j], rs[m]) + f(i, m))

    return round(f(0, 0) * 1000)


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
