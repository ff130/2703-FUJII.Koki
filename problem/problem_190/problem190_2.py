from fractions import Fraction


def solve(m):
    # 重み付き相加相乗平均の不等式より、x_i / i がすべて等しいとき積が最大になる。
    # Σ x_i = m かつ x_i = c·i から c = 2 / (m + 1)、つまり x_i = 2i / (m + 1)。
    # 有理数で厳密に積を求め、整数部分を返す。
    p = Fraction(1)
    for i in range(1, m + 1):
        p *= Fraction(2 * i, m + 1) ** i
    return p.numerator // p.denominator


def test_example():
    b = solve(10)
    expected = 4112
    assert b == expected


def test_tema():
    b = sum(solve(m) for m in range(2, 16))
    expected = 371048281
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(m) for m in range(2, 16))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
