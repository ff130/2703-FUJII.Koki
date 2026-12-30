from collections import Counter
from fractions import Fraction
from math import lcm


def _primes(n):
    sieve = [True] * (n + 1)
    sieve[0:2] = [False, False]
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = [False] * len(sieve[i * i :: i])
    return [i for i in range(n + 1) if sieve[i]]


def _filter(cands, N):
    """素数 p の倍数だけの部分和は、分母に p を含んではならない。
    どの有効な部分集合にも現れない数を候補から除く。"""
    cands = set(cands)
    changed = True
    while changed:
        changed = False
        for p in reversed(_primes(N)):
            if p < 5:
                break
            mult = sorted(k for k in cands if k % p == 0)
            if not mult or len(mult) > 20:
                continue
            terms = [Fraction(1, k * k) for k in mult]
            used = 0
            for mask in range(1, 1 << len(mult)):
                s = sum(terms[i] for i in range(len(mult)) if mask >> i & 1)
                if s.denominator % p != 0:
                    used |= mask
            for i, k in enumerate(mult):
                if not used >> i & 1:
                    cands.discard(k)
                    changed = True
    return sorted(cands)


def _subset_sums(values, limit):
    sums = Counter({0: 1})
    for v in values:
        new = Counter(sums)
        for s, c in sums.items():
            if s + v <= limit:
                new[s + v] += c
        sums = new
    return sums


def solve(N=80):
    cands = _filter(range(2, N + 1), N)
    L = 1
    for k in cands:
        L = lcm(L, k * k)
    values = [L // (k * k) for k in cands]
    target = L // 2
    half = len(values) // 2
    left = _subset_sums(values[:half], target)
    right = _subset_sums(values[half:], target)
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
