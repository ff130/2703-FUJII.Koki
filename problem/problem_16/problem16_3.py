def solve(n):
    # 10進の各桁を下位から配列で持ち、2倍を n 回繰り返す
    digits = [1]
    for _ in range(n):
        carry = 0
        for i in range(len(digits)):
            v = digits[i] * 2 + carry
            digits[i] = v % 10
            carry = v // 10
        if carry:
            digits.append(carry)
    return sum(digits)


def test_example():
    b = solve(15)
    expected = 26
    assert b == expected


def test_tema():
    b = solve(1000)
    expected = 1366
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
