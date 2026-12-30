from functools import lru_cache
from itertools import combinations, permutations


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


@lru_cache(maxsize=None)
def count_primes(digits):
    """digits(数字の文字列)をすべて 1 回ずつ使って作れる素数の個数"""
    if len(digits) == 1:
        return int(is_prime(int(digits)))
    # 数字の和が 3 の倍数なら、どう並べても 3 で割り切れる
    if sum(map(int, digits)) % 3 == 0:
        return 0
    # 2 桁以上の素数の末尾は 1, 3, 7, 9 に限られる
    return sum(
        is_prime(int("".join(head) + last))
        for last in digits
        if last in "1379"
        for head in permutations(digits.replace(last, ""))
    )


@lru_cache(maxsize=None)
def count_sets(digits):
    """digits(昇順の文字列)をちょうど使い切る素数の集合の個数"""
    if not digits:
        return 1
    # 最小の数字を含む要素を先に決めることで、順序違いの重複を防ぐ
    first, rest = digits[0], digits[1:]
    total = 0
    for size in range(len(rest) + 1):
        for chosen in combinations(rest, size):
            primes = count_primes(first + "".join(chosen))
            if primes:
                remaining = "".join(c for c in rest if c not in chosen)
                total += primes * count_sets(remaining)
    return total


def solve(n):
    return count_sets("123456789"[:n])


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
