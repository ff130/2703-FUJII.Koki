from math import prod


def solve(m):
    # Σ x_i = m の下で Σ i·log x_i を最大化する。
    # 偏微分が等しい条件 i / x_i = λ と総和の条件から、x_i = 2i / (m + 1)。
    # 分母をまとめると P_m = Π (2i)^i / (m + 1)^(1 + 2 + … + m)。
    # 整数の割り算で切り捨てるので、誤差は生じない。
    num = prod((2 * i) ** i for i in range(1, m + 1))
    den = (m + 1) ** (m * (m + 1) // 2)
    return num // den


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
