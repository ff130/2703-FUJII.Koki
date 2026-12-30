from math import isqrt


def solve(n, d):
    """分母の範囲が d での √n の最適近似値の分母を返す(n は平方数でない)"""
    a0 = isqrt(n)
    # √n の連分数展開 [a0; a1, a2, ...] から漸近分数 p/q を作る
    p0, q0, p1, q1 = 1, 0, a0, 1
    m, g, a = 0, 1, a0
    while True:
        m = g * a - m
        g = (n - m * m) // g
        a = (a0 + m) // g
        if a * q1 + q0 > d:
            break
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    # 分母 d 以下で最大の中間近似分数
    t = (d - q0) // q1
    ps, qs = p0 + t * p1, q0 + t * q1
    # p1/q1 と ps/qs は √n の反対側にあるので、中点と √n を比べる
    # 小さい側を x/y、大きい側を u/v とすると
    # x/y が近い ⇔ 2√n < x/y + u/v ⇔ 4n(yv)^2 < (xv + uy)^2
    if p1 * p1 < n * q1 * q1:
        x, y, u, v = p1, q1, ps, qs
    else:
        x, y, u, v = ps, qs, p1, q1
    if 4 * n * (y * v) ** 2 < (x * v + u * y) ** 2:
        return y
    return v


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
