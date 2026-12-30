from itertools import permutations

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(m):
    """ミラー・ラビン法による素数判定(底 2, 3, 5, 7 で m < 3,215,031,751 なら確定的)"""
    if m < 2:
        return False
    for p in SMALL_PRIMES:
        if m % p == 0:
            return m == p
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7):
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


def count_primes(digits):
    """digits の数字をすべて 1 回ずつ使って作れる素数の個数"""
    # 2 桁以上で数字の和が 3 の倍数なら、どう並べても 3 で割り切れる
    if len(digits) > 1 and sum(digits) % 3 == 0:
        return 0
    return sum(
        is_prime(int("".join(map(str, p))))
        for p in permutations(digits)
        if len(p) == 1 or p[-1] in (1, 3, 7, 9)
    )


def solve(n):
    size = 1 << n
    primes = [0] * size
    for mask in range(1, size):
        primes[mask] = count_primes([i + 1 for i in range(n) if mask >> i & 1])

    # ways[mask]: mask の数字をちょうど使い切る素数の集合の個数
    ways = [0] * size
    ways[0] = 1
    for mask in range(1, size):
        # 最小の数字を含む要素を先に決めることで、順序違いの重複を防ぐ
        low = mask & -mask
        rest = mask ^ low
        sub = rest
        while True:
            ways[mask] += primes[sub | low] * ways[rest ^ sub]
            if sub == 0:
                break
            sub = (sub - 1) & rest
    return ways[size - 1]


def test_example():
    for n, expected in [(3, 2), (4, 9), (7, 1205)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(9)
    expected = 44680
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
