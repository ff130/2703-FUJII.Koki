def _decimal_palindromes(n):
    """n 未満の10進回文数を、左半分から組み立てて列挙する。"""
    length = 1
    while True:
        half_len = (length + 1) // 2
        start = 10 ** (half_len - 1)
        if start >= n:
            return
        for left in range(start, 10 * start):
            s = str(left)
            if length % 2 == 0:
                x = int(s + s[::-1])
            else:
                x = int(s + s[-2::-1])
            if x >= n:
                break
            yield x
        length += 1


def solve(n):
    total = 0
    for x in _decimal_palindromes(n):
        # 偶数は2進の末尾が0になり、先頭の1と一致しないので除外できる
        if x & 1:
            b = bin(x)[2:]
            if b == b[::-1]:
                total += x
    return total


def test_example():
    b = solve(10)
    expected = 25
    assert b == expected
    b = solve(1000)
    expected = 1772
    assert b == expected
    b = solve(10000)
    expected = 18228
    assert b == expected


def test_tema():
    b = solve(10**6)
    expected = 872187
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10**6)  # 本題の引数
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
