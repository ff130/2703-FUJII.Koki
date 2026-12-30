def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def solve(d):
    lo = 10 ** (d - 1)
    hi = 10 ** d - 1
    best = 0
    for a in range(hi, lo - 1, -1):
        if a * hi <= best:
            break  # これ以降の a では best を超えられない
        for b in range(hi, a - 1, -1):
            p = a * b
            if p <= best:
                break  # b を小さくしても積は減るだけ
            if is_palindrome(p):
                best = p
                break
    return best


def test_example():
    b = solve(2)
    expected = 9009
    assert b == expected


def test_tema():
    b = solve(3)
    expected = 906609
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(3)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
