from math import isqrt


def _base_primes(limit):
    """limit 以下の素数のリスト(エラトステネスの篩)。"""
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if sieve[i]]


def _segment_sieve(lo, hi):
    """[lo, hi) の各数が素数かどうかを表す bytearray(区間篩)。"""
    seg = bytearray([1]) * (hi - lo)
    for p in _base_primes(isqrt(hi - 1) + 1):
        start = max(p * p, (lo + p - 1) // p * p)
        if start >= hi:
            continue
        seg[start - lo :: p] = bytes(len(range(start - lo, hi - lo, p)))
    for x in range(lo, min(2, hi)):
        seg[x - lo] = 0
    return seg


def solve(n):
    def num(r, c):
        return r * (r - 1) // 2 + c

    r_lo = max(1, n - 2)
    r_hi = n + 2
    lo = num(r_lo, 1)
    hi = num(r_hi, r_hi) + 1
    seg = _segment_sieve(lo, hi)

    def is_p(r, c):
        if r < r_lo or r > r_hi or c < 1 or c > r:
            return False
        return seg[num(r, c) - lo] == 1

    def prime_neighbors(r, c):
        res = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if (dr or dc) and is_p(r + dr, c + dc):
                    res.append((r + dr, c + dc))
        return res

    total = 0
    base = num(n, 0)
    for c in range(1, n + 1):
        if seg[base + c - lo] != 1:
            continue
        nb = prime_neighbors(n, c)
        if len(nb) >= 2 or any(len(prime_neighbors(r, cc)) >= 2 for r, cc in nb):
            total += base + c
    return total


def test_example():
    for arg, expected in [(2, 5), (8, 60), (9, 37), (10000, 950007619)]:
        b = solve(arg)
        assert b == expected


def test_tema():
    b = solve(5678027) + solve(7208785)
    expected = 322303240771079935
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5678027) + solve(7208785)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
