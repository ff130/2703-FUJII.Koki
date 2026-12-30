from collections import Counter
from fractions import Fraction
from math import lcm


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))


def prune(N):
    """5 以上の素数 p について、p の倍数だけの部分和の分母に p が残る数は使えない。
    どの有効な部分和にも現れない数を、変化がなくなるまで除く。"""
    alive = set(range(2, N + 1))
    while True:
        removed = False
        for p in range(N, 4, -1):
            if not is_prime(p):
                continue
            ms = [k for k in sorted(alive) if k % p == 0]
            if not ms or len(ms) > 20:
                continue
            # 部分和を、使った数のビット集合ごとに作る
            sums = {0: Fraction(0)}
            for i, k in enumerate(ms):
                t = Fraction(1, k * k)
                for mask, s in list(sums.items()):
                    sums[mask | (1 << i)] = s + t
            ok = 0
            for mask, s in sums.items():
                if mask and s.denominator % p:
                    ok |= mask
            for i, k in enumerate(ms):
                if not (ok >> i) & 1:
                    alive.discard(k)
                    removed = True
        if not removed:
            return sorted(alive)


def half_sums(vals, cap):
    c = Counter([0])
    for v in vals:
        nxt = c.copy()
        for s, n in c.items():
            if s + v <= cap:
                nxt[s + v] += n
        c = nxt
    return c


def solve(N=80):
    nums = prune(N)
    L = lcm(*(k * k for k in nums))
    vals = [L // (k * k) for k in nums]
    goal = L // 2
    m = len(vals) // 2
    a = half_sums(vals[:m], goal)
    b = half_sums(vals[m:], goal)
    return sum(n * a[goal - s] for s, n in b.items() if goal - s in a)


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
