def solve(n):
    target = "".join(str(d) for d in range(1, n + 1))
    products = set()
    a = 1
    # a < b としてよい(a = b なら同じ数字が重複するため)
    while len(str(a)) + len(str(a + 1)) + len(str(a * (a + 1))) <= n:
        b = a + 1
        while True:
            s = f"{a}{b}{a * b}"
            if len(s) > n:
                break
            if len(s) == n and "".join(sorted(s)) == target:
                products.add(a * b)
            b += 1
        a += 1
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
