def solve(n):
    # k 桁で条件を満たす個数の閉じた式(包除原理を整理したもの)
    #   15*16^(k-1) - 43*15^(k-1) + 41*14^(k-1) - 13^k
    total = sum(
        15 * 16 ** (k - 1) - 43 * 15 ** (k - 1) + 41 * 14 ** (k - 1) - 13**k
        for k in range(1, n + 1)
    )
    return format(total, "X")


def test_example():
    b = solve(3)
    expected = "4"
    assert b == expected


def test_tema():
    b = solve(16)
    expected = "3D58725572C62302"
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(16)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
