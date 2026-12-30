def solve(m):
    # ラグランジュの未定乗数法より、log P = Σ i·log x_i を Σ x_i = m の下で最大化すると
    # i / x_i = λ(一定)となり、x_i = 2i / (m + 1) が最適。
    # P_m = Π (2i)^i / (m + 1)^(m(m+1)/2) を整数で厳密に計算し、切り捨てる。
    numerator = 1
    for i in range(1, m + 1):
        numerator *= (2 * i) ** i
    denominator = (m + 1) ** (m * (m + 1) // 2)
    return numerator // denominator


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
