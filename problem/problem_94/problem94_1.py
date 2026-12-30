from math import isqrt


def _area_is_positive_integer(a, b):
    # 面積 = (b/4)·√(4a² − b²)。16·面積² = b²(4a² − b²)
    s = 4 * a * a - b * b
    if s <= 0:
        return False
    r = isqrt(s)
    if r * r != s:
        return False
    return (b * r) % 4 == 0


def solve(L):
    # b = a ± 1 のとき 3(4a² − b²) = (3a ∓ 1)² − 4 なので、
    # 4a² − b² = t² は X² − 3t² = 4(X = 3a ∓ 1)となる。
    # X, t は共に偶数となり、x² − 3y² = 1(ペル方程式)の解 x = X/2 から a を候補として得る。
    total = 0
    x, y = 2, 1
    while True:
        if 2 * (2 * x - 1) // 3 > L + 3:
            break
        for num in (2 * x + 1, 2 * x - 1):
            if num % 3:
                continue
            a = num // 3
            for b in (a + 1, a - 1):
                if b > 0 and 2 * a + b <= L and _area_is_positive_integer(a, b):
                    total += 2 * a + b
        x, y = 2 * x + 3 * y, x + 2 * y
    return total


def test_example():
    b = solve(16)
    expected = 16
    assert b == expected
    b = solve(100)
    expected = 66
    assert b == expected
    b = solve(1000)
    expected = 984
    assert b == expected


def test_tema():
    b = solve(1000000000)
    expected = 518408346
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
