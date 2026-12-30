from itertools import permutations


def solve(n):
    digits = "".join(str(d) for d in range(1, n + 1))
    # 桁の分け方 (a の桁数 i, b の桁数 j) を、ありうるものに絞る
    # a ≤ b としてよく、積の桁数は max(i, j) 以上で i + j 以下
    splits = []
    for i in range(1, n):
        for j in range(i, n - i):
            k = n - i - j
            if j <= k <= i + j:
                splits.append((i, i + j))
    products = set()
    for p in permutations(digits):
        s = "".join(p)
        for i, ij in splits:
            c = int(s[ij:])
            if int(s[:i]) * int(s[i:ij]) == c:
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
