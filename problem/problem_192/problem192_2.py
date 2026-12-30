from math import isqrt


def solve(n, d):
    """分母の範囲が d での √n の最適近似値の分母を返す(n は平方数でない)"""
    a0 = isqrt(n)
    # √n の連分数展開から漸近分数 h/k を作る
    h0, k0, h1, k1 = 1, 0, a0, 1
    m, g, a = 0, 1, a0
    while True:
        m = g * a - m
        g = (n - m * m) // g
        a = (a0 + m) // g
        if a * k1 + k0 > d:
            break
        h0, k0, h1, k1 = h1, k1, a * h1 + h0, a * k1 + k0
    # 分母 d 以下で最大の中間近似分数 (h0 + t h1)/(k0 + t k1)
    t = (d - k0) // k1
    hs, ks = h0 + t * h1, k0 + t * k1
    # h1/k1 と hs/ks は √n の両側にある。左側を l、右側を r とする
    if h1 * h1 < n * k1 * k1:
        (lh, lk), (rh, rk) = (h1, k1), (hs, ks)
    else:
        (lh, lk), (rh, rk) = (hs, ks), (h1, k1)
    # 左が近い ⇔ 2√n < lh/lk + rh/rk ⇔ 4n(lk·rk)^2 < (lh·rk + rh·lk)^2
    left_closer = 4 * n * (lk * rk) ** 2 < (lh * rk + rh * lk) ** 2
    best_k = lk if left_closer else rk
    return best_k


def test_example():
    b = solve(13, 20)
    expected = 5
    assert b == expected
    b = solve(13, 30)
    expected = 28
    assert b == expected


def test_tema():
    b = sum(solve(n, 10**12) for n in range(2, 100001) if isqrt(n) ** 2 != n)
    expected = 57060635927998347
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(n, 10**12) for n in range(2, 100001) if isqrt(n) ** 2 != n)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
