def solve(n):
    """n 以下の全ての素数の和を返す(エラトステネスの篩)。"""
    if n < 2:
        return 0
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    i = 2
    while i * i <= n:
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
        i += 1
    return sum(i for i in range(n + 1) if sieve[i])


def test_example():
    b = solve(10)
    expected = 17
    assert b == expected


def test_tema():
    b = solve(2000000)
    expected = 142913828922
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(2000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
