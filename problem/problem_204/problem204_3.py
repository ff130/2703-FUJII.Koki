def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(2, n + 1) if sieve[i]]


def solve(n, limit):
    if limit < 1:
        return 0
    primes = primes_upto(n)
    if not primes:
        return 1
    # 大きい素数から指数を決める。2 だけが残ったら、2 の累乗の個数は bit_length で求まる
    odd = sorted((p for p in primes if p != 2), reverse=True)
    has_two = primes[0] == 2
    m = len(odd)

    def count(idx, rest):
        # rest = limit // これまでの積
        if idx == m:
            return rest.bit_length() if has_two else 1
        p = odd[idx]
        total = 0
        while rest:
            total += count(idx + 1, rest)
            rest //= p
        return total

    return count(0, limit)


def test_example():
    b = solve(5, 10**8)
    expected = 1105
    assert b == expected


def test_tema():
    b = solve(100, 10**9)
    expected = 2944730
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100, 10**9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
