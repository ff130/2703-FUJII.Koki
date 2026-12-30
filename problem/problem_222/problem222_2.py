import math


def gap(R, a, b):
    # 半径 a, b の球を筒の反対側の壁に接させたときの、中心の軸方向の差
    return math.sqrt((a + b) ** 2 - (2 * R - a - b) ** 2)


def best_order(R, rs):
    # 小さい順に、鎖の左端か右端へ付け足す(谷型の並び)。経路も復元する
    n = len(rs)
    dp = {(0, 0): (0.0, (rs[0],))}
    for k in range(1, n):
        nxt = {}
        for (i, j), (v, order) in dp.items():
            cands = (((k, j), v + gap(R, rs[k], rs[i]), (rs[k],) + order),
                     ((i, k), v + gap(R, rs[j], rs[k]), order + (rs[k],)))
            for key, nv, no in cands:
                if key not in nxt or nv < nxt[key][0]:
                    nxt[key] = (nv, no)
        dp = nxt
    return min(dp.values(), key=lambda t: t[0] + t[1][0] + t[1][-1])[1]


def place(R, order):
    # 球を交互に反対側の壁へ寄せて置き、(x, z, r) の一覧と長さを返す
    pts = []
    z = order[0]
    for idx, r in enumerate(order):
        if idx > 0:
            z += gap(R, order[idx - 1], r)
        x = (R - r) * (1 if idx % 2 == 0 else -1)
        pts.append((x, z, r))
    return pts, z + order[-1]


def solve(R, lo, hi):
    rs = list(range(lo, hi + 1))
    order = best_order(R, rs)
    pts, length = place(R, order)
    # 隣り合わない球も含め、すべての組が重ならないことを確かめる
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            xa, za, ra = pts[a]
            xb, zb, rb = pts[b]
            assert math.hypot(xa - xb, za - zb) >= ra + rb - 1e-9
    return round(length * 1000)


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
