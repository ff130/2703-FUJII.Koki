from itertools import permutations


def solve(n):
    digits = "".join(str(d) for d in range(1, n + 1))
    products = set()
    # a の桁数 i ≤ b の桁数 j、積の桁数 k は j 以上 i + j 以下
    for i in range(1, n):
        for j in range(i, n - i):
            k = n - i - j
            if not (j <= k <= i + j):
                continue
            for pa in permutations(digits, i):
                a = int("".join(pa))
                rest_a = [d for d in digits if d not in pa]
                for pb in permutations(rest_a, j):
                    c = a * int("".join(pb))
                    rest_b = "".join(d for d in rest_a if d not in pb)
                    # 残りの数字が、積の桁とちょうど一致するか
                    if "".join(sorted(str(c))) == rest_b:
                        products.add(c)
    return sum(products)


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")


def test_example():
    b = solve(4)
    expected = 12
    assert b == expected
    b = solve(5)
    expected = 52
    assert b == expected
    b = solve(8)
    expected = 13458
    assert b == expected


def test_tema():
    b = solve(9)
    expected = 45228
    assert b == expected
