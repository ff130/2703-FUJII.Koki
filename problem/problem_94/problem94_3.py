from math import isqrt


def _has_integer_area(a, b):
    # 16·面積² = b²(4a² − b²)。面積が正の整数かを整数演算で判定する
    s = 4 * a * a - b * b
    if s <= 0:
        return False
    r = isqrt(s)
    return r * r == s and (b * r) % 4 == 0


def solve(L):
    # b = a ± 1 のとき、4a² − b² = t² は (3a ∓ 1)² − 3t² = 4 と同値。
    # X = 3a ∓ 1 と t は偶数に限られるので、X = 2x として
    # ペル方程式 x² − 3y² = 1 の解を順に作り、a の候補を得る。
    total = 0
    x, y = 2, 1
    while 2 * ((2 * x - 1) // 3) <= L + 3:
        for num in (2 * x - 1, 2 * x + 1):
            if num % 3 != 0:
                continue
            a = num // 3
            for b in (a - 1, a + 1):
                p = 2 * a + b
                if b > 0 and p <= L and _has_integer_area(a, b):
                    total += p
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
