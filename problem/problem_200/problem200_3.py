_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def _primes(n):
    is_p = bytearray([1]) * (n + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if is_p[i]:
            is_p[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if is_p[i]]


def _is_prime(n):
    if n < 2:
        return False
    for w in _WITNESSES:
        if n % w == 0:
            return n == w
    d, r = n - 1, 0
    while not d & 1:
        d >>= 1
        r += 1
    for a in _WITNESSES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _prime_proof(n):
    s = str(n)
    for i in range(len(s)):
        w = 10 ** (len(s) - 1 - i)
        cur = int(s[i])
        base = n - cur * w
        for d in range(10):
            if d != cur and _is_prime(base + d * w):
                return False
    return True


def _sqube_candidates(limit):
    ps = _primes(int((limit // 8) ** 0.5) + 2)
    res = []
    for q in ps:
        q3 = q**3
        if 4 * q3 > limit:
            break
        for p in ps:
            n = p * p * q3
            if n > limit:
                break
            if p != q and "200" in str(n):
                res.append(n)
    res.sort()
    return res


def solve(k=200):
    limit = 10**6
    while True:
        good = [n for n in _sqube_candidates(limit) if _prime_proof(n)]
        if len(good) >= k:
            return good[k - 1]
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
