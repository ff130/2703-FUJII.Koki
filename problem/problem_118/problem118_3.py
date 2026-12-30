from functools import lru_cache
from itertools import permutations


def is_prime(m):
    """ミラー・ラビン法による素数判定(底 2, 3, 5, 7 で m < 3,215,031,751 なら確定的)"""
    if m < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % p == 0:
            return m == p
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def count_primes(mask):
    """mask が表す数字をすべて 1 回ずつ使って作れる素数の個数"""
    digits = [d for d in range(1, 10) if mask >> (d - 1) & 1]
    if len(digits) == 1:
        return int(is_prime(digits[0]))
    # 数字の和が 3 の倍数なら、どう並べても 3 で割り切れる
    if sum(digits) % 3 == 0:
        return 0
    count = 0
    # 2 桁以上の素数の末尾は 1, 3, 7, 9 に限られる
    for last in {1, 3, 7, 9}.intersection(digits):
        others = [str(d) for d in digits if d != last]
        for head in permutations(others):
            count += is_prime(int("".join(head)) * 10 + last)
    return count


def solve(n):
    full = (1 << n) - 1
    primes = [0] + [count_primes(mask) for mask in range(1, full + 1)]

    @lru_cache(maxsize=None)
    def count_sets(mask):
        """mask の数字をちょうど使い切る素数の集合の個数"""
        if mask == 0:
            return 1
        low = mask & -mask
        total = 0
        sub = mask
        while sub:
            # 最小の数字を含む要素を先に決めることで、順序違いの重複を防ぐ
            if sub & low and primes[sub]:
                total += primes[sub] * count_sets(mask ^ sub)
            sub = (sub - 1) & mask
        return total

    return count_sets(full)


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
