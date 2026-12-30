def _primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime_proof(n):
    s = str(n)
    length = len(s)
    for i in range(length):
        place = 10 ** (length - 1 - i)
        base = n - int(s[i]) * place
        for d in range(10):
            if d == int(s[i]):
                continue
            if _is_prime(base + d * place):
                return False
    return True


def _candidates(limit):
    primes = _primes_upto(int((limit / 8) ** 0.5) + 1)
    result = []
    for q in primes:
        q3 = q**3
        if q3 * 4 > limit:
            break
        for p in primes:
            n = p * p * q3
            if n > limit:
                break
            if p != q and "200" in str(n):
                result.append(n)
    return sorted(result)


def solve(k=200):
    limit = 10**6
    while True:
        found = [n for n in _candidates(limit) if _prime_proof(n)]
        if len(found) >= k:
            return found[k - 1]
        limit *= 10


def test_example():
    b = solve(1)
    expected = 200
    assert b == expected
    b = solve(2)
    expected = 1992008
    assert b == expected


def test_tema():
    b = solve(200)
    expected = 229161792008
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(200)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
