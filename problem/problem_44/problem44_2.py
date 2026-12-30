from math import isqrt


def is_pentagonal(x):
    """x が五角数か判定する。x = n(3n-1)/2 ⇔ 24x+1 が平方数 s^2 で s ≡ 5 (mod 6)。"""
    if x <= 0:
        return False
    t = 24 * x + 1
    s = isqrt(t)
    return s * s == t and s % 6 == 5


def solve(N=10000):
    """1 ≤ j < k ≤ N で、和と差がともに五角数となる組の差 D の最小値を返す(無ければ 0)。"""
    pent = [n * (3 * n - 1) // 2 for n in range(N + 1)]
    best = 0
    for k in range(2, N + 1):
        # k を固定したときの最小の差は P_k - P_{k-1} = 3k-2。k とともに増えるので打ち切れる
        if best and 3 * k - 2 >= best:
            break
        pk = pent[k]
        for j in range(k - 1, 0, -1):
            d = pk - pent[j]  # j が小さくなるほど d は大きくなる
            if best and d >= best:
                break
            if is_pentagonal(d) and is_pentagonal(pk + pent[j]):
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
