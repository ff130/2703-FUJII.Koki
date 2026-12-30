from collections import defaultdict
from fractions import Fraction
from math import lcm


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q**0.5) + 1))]


def usable_numbers(N):
    """5 以上の素数 p について、p の倍数の部分和は分母に p を残してはならない。
    有効な部分和に一度も現れない数を、変化しなくなるまで取り除く。"""
    pool = set(range(2, N + 1))
    big_primes = [q for q in reversed(primes_upto(N)) if q >= 5]
    changed = True
    while changed:
        changed = False
        for p in big_primes:
            group = sorted(k for k in pool if k % p == 0)
            if not group or len(group) > 20:
                continue
            fr = [Fraction(1, k * k) for k in group]
            seen = 0
            sums = [Fraction(0)]
            for i in range(len(group)):
                sums += [s + fr[i] for s in sums]
            for mask in range(1, len(sums)):
                if sums[mask].denominator % p:
                    seen |= mask
            for i, k in enumerate(group):
                if not seen & (1 << i):
                    pool.remove(k)
                    changed = True
    return sorted(pool)


def count_sums(vals, cap):
    table = {0: 1}
    for v in vals:
        nxt = defaultdict(int, table)
        for s, c in table.items():
            if s + v <= cap:
                nxt[s + v] += c
        table = nxt
    return table


def solve(N=80):
    nums = usable_numbers(N)
    L = lcm(*(k * k for k in nums))
    weights = [L // (k * k) for k in nums]
    target = L // 2
    mid = len(weights) // 2
    left = count_sums(weights[:mid], target)
    right = count_sums(weights[mid:], target)
    return sum(c * left.get(target - s, 0) for s, c in right.items())


def test_example():
    b = solve(45)
    expected = 3
    assert b == expected


def test_tema():
    b = solve(80)
    expected = 301
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(80)  # 本題の引数
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
