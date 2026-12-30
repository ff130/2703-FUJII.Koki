def solve(a):
    """((a-1)^n + (a+1)^n) mod a^2 の、正の整数 n についての最大値を返す(a >= 3)。

    二項展開すると a^2 以上の次数の項は消え、
      n が偶数: r = 2
      n が奇数: r = 2na mod a^2 = a * (2n mod a)
    となる。2n mod a (n は奇数) の最大値は、
      a が奇数: a - 1(n と n + a は偶奇が異なり、2n mod a は同じなので、すべての偶奇を取れる)
      a が偶数: 2n mod a は偶数なので a - 2 以下。n = a/2 - 1 か n = a - 1 の
                うち奇数のもので a - 2 になる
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
