from math import isqrt


def closer(a, b, c, e, n):
    """a/b < √n < c/e のとき、a/b の方が √n に近ければ True(整数だけで厳密に比較)"""
    # √n - a/b < c/e - √n  ⇔  2√n·b·e < a·e + b·c  ⇔  4n(be)^2 < (ae+bc)^2
    return 4 * n * (b * e) ** 2 < (a * e + b * c) ** 2


def solve(n, d):
    """分母の範囲が d での √n の最適近似値の分母を返す(n は平方数でない)"""
    a0 = isqrt(n)
    # 連分数展開の漸近分数 p/q を順に作る
    p_prev, q_prev = 1, 0
    p, q = a0, 1
    m, den, a = 0, 1, a0
    while True:
        m = den * a - m
        den = (n - m * m) // den
        a = (a0 + m) // den
        p_next, q_next = a * p + p_prev, a * q + q_prev
        if q_next > d:
            break
        p_prev, q_prev, p, q = p, q, p_next, q_next
    # 中間近似分数 (p_prev + t p)/(q_prev + t q) で分母 d 以下の最大の t
    t = (d - q_prev) // q
    if 2 * t < a:
        return q  # 中間近似分数は漸近分数 p/q より遠い
    sp, sq = p_prev + t * p, q_prev + t * q
    # sp/sq と p/q は √n の反対側にある
    if p * p < n * q * q:  # p/q < √n < sp/sq
        return q if closer(p, q, sp, sq, n) else sq
    return sq if closer(sp, sq, p, q, n) else q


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
