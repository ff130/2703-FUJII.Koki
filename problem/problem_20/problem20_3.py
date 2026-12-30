def solve(n):
    digits = [1]  # 下の桁から順に並べた10進の各桁
    for k in range(2, n + 1):
        carry = 0
        for i in range(len(digits)):
            v = digits[i] * k + carry
            digits[i] = v % 10
            carry = v // 10
        while carry:
            digits.append(carry % 10)
            carry //= 10
    return sum(digits)


def test_example():
    b = solve(10)
    expected = 27
    assert b == expected


def test_tema():
    b = solve(100)
    expected = 648
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
