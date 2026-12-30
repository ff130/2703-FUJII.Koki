def _primes_up_to(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if flags[i]:
            flags[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i, f in enumerate(flags) if f]


def solve(a=5, b=1000000):
    # 最後の p_2(b を超える最初の素数)まで得られるよう上限を広げる
    limit = b + 1000
    primes = _primes_up_to(limit)
    while primes[-1] <= b:
        limit *= 2
        primes = _primes_up_to(limit)

    total = 0
    for p1, p2 in zip(primes, primes[1:]):
        if p1 < a:
            continue
        if p1 > b:
            break
        m = 10 ** len(str(p1))
        # k*m + p1 ≡ 0 (mod p2) の最小解。p1 < p2 より k = 0 にはならない
        k = (-p1 * pow(m, -1, p2)) % p2
        total += k * m + p1
    return total


def test_example():
    b = solve(19, 19)
    expected = 1219
    assert b == expected


def test_tema():
    b = solve(5, 1000000)
    expected = 18613426663617118
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5, 1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
