def solve(a):
    """((a-1)^n + (a+1)^n) mod a^2 の、正の整数 n についての最大値を返す(a >= 3)。

    二項展開により、n が偶数なら r = 2、n が奇数なら r = a * (2n mod a)。
    奇数 n についての 2n mod a の最大値は、
      a が奇数: a - 1
      a が偶数: a - 2(2n mod a は必ず偶数。n = a - 1 で達する)
    """
    return a * (a - 1 if a % 2 == 1 else a - 2)


def test_example():
    b = solve(7)
    expected = 42
    assert b == expected


def test_tema():
    b = sum(solve(a) for a in range(3, 1001))
    expected = 333082500
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(a) for a in range(3, 1001))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
