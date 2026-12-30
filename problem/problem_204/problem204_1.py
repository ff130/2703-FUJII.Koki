def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def solve(n, limit):
    if limit < 1:
        return 0
    # 大きい素数から順に指数を決め、最後の素数 2 は個数を直接数える
    primes = sorted(primes_upto(n), reverse=True)
    if not primes:
        return 1
    last = len(primes) - 1

    def count(idx, rest):
        # rest = limit // (これまでの積)。rest 以下で primes[idx:] だけからなる数の個数
        if idx == last:
            return rest.bit_length() if primes[idx] == 2 else _count_single(primes[idx], rest)
        total = 0
        p = primes[idx]
        r = rest
        while r >= 1:
            total += count(idx + 1, r)
            r //= p
        return total

    def _count_single(p, rest):
        c = 0
        while rest >= 1:
            c += 1
            rest //= p
        return c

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
