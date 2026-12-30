def _primes_up_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def solve(a=5, b=1000000):
    # p_1 の次の素数 p_2 まで含むよう、上限を広げながらふるう
    limit = b + 1000
    while True:
        primes = _primes_up_to(limit)
        if primes[-1] > b:
            break
        limit *= 2

    total = 0
    for i in range(len(primes) - 1):
        p1 = primes[i]
        if p1 < a:
            continue
        if p1 > b:
            break
        p2 = primes[i + 1]
        m = 10 ** len(str(p1))
        # k * m + p1 ≡ 0 (mod p2) → k ≡ -p1 * m^{-1} (mod p2)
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
