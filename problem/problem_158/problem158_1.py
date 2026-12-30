from math import comb


def solve(n):
    # 文字の選び方 C(26, n) × 上昇がちょうど1か所の並べ方(オイラー数 A(n,1) = 2^n - n - 1)
    # 並べ方は、文字集合を空でない2つの部分(前半・後半、各々降順)に分ける方法 2^n - 2 から、
    # 境界で上昇が生じない分割 n - 1 通りを引いたもの
    return comb(26, n) * (2**n - n - 1)


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = max(solve(n) for n in range(1, 27))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")


def test_example():
    b = solve(3)
    expected = 10400
    assert b == expected


def test_tema():
    b = max(solve(n) for n in range(1, 27))
    expected = 409511334375
    assert b == expected
