_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def _sieve(n):
    flags = bytearray([1]) * (n + 1)
    flags[0] = flags[1] = 0
    i = 2
    while i * i <= n:
        if flags[i]:
            flags[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
        i += 1
    return [i for i, f in enumerate(flags) if f]


def _is_prime(n):
    if n < 2:
        return False
    for b in _BASES:
        if n % b == 0:
            return n == b
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _BASES:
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


def _is_prime_proof(n):
    digits = str(n)
    m = len(digits)
    for i, ch in enumerate(digits):
        w = 10 ** (m - 1 - i)
        rest = n - int(ch) * w
        for d in range(10):
            if str(d) != ch and _is_prime(rest + d * w):
                return False
    return True


def _squbes_with_200(limit):
    primes = _sieve(int((limit // 8) ** 0.5) + 2)
    out = []
    for q in primes:
        q3 = q * q * q
        if 4 * q3 > limit:
            break
        for p in primes:
            n = p * p * q3
            if n > limit:
                break
            if p != q and "200" in str(n):
                out.append(n)
    out.sort()
    return out


def solve(k=200):
    limit = 10**6
    while True:
        hits = [n for n in _squbes_with_200(limit) if _is_prime_proof(n)]
        if len(hits) >= k:
            return hits[k - 1]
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
