K = (1, 3, 7, 9, 13, 27)
SMALL_PRIMES = [p for p in range(2, 100) if all(p % q for q in range(2, p))]
MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(m):
    if m < 2:
        return False
    for p in SMALL_PRIMES:
        if m % p == 0:
            return m == p
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def is_valid(n):
    sq = n * n
    for k in range(1, 28):
        if is_prime(sq + k) != (k in K):
            return False
    return True


def solve(N):
    total = 0
    # 小さい n は直接調べる(n^2+k が小さな素数そのものになる場合への対処)
    for n in range(1, min(N, 10)):
        if is_valid(n):
            total += n
    # 法 p で n^2+k ≡ 0 となる剰余を除外するための表(n >= 10 では n^2+1 > 97)
    bad = {}
    for p in SMALL_PRIMES:
        bad[p] = [any((r * r + k) % p == 0 for k in K) for r in range(p)]
    W = 2 * 3 * 5 * 7
    residues = [r for r in range(W)
                if not any(bad[p][r % p] for p in (2, 3, 5, 7))]
    filters = [(p, bad[p]) for p in SMALL_PRIMES if p > 7]
    for base in range(0, N, W):
        for r in residues:
            n = base + r
            if n < 10 or n >= N:
                continue
            ok = True
            for p, tb in filters:
                if tb[n % p]:
                    ok = False
                    break
            if ok and is_valid(n):
                total += n
    return total


def test_example():
    b = solve(11)
    expected = 10
    assert b == expected
    b = solve(1000000)
    expected = 1242490
    assert b == expected


def test_tema():
    b = solve(150000000)
    expected = 676333270
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(150000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
