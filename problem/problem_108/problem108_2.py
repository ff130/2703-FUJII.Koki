import heapq


def solve(n):
    """1/x + 1/y = 1/n (x <= y) を満たす正の整数解の個数を返す。

    (x - n)(y - n) = n^2 と変形できるので、個数は (d(n^2) + 1) / 2。
    n = Π p^e のとき d(n^2) = Π (2e + 1)。
    """
    divisors = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        divisors *= 2 * e + 1
        p += 1
    if n > 1:
        divisors *= 3
    return (divisors + 1) // 2


def next_prime(p):
    """p より大きい最小の素数を返す。"""
    p += 1
    while any(p % d == 0 for d in range(2, int(p**0.5) + 1)):
        p += 1
    return p


def find_min_n(limit):
    """solve(n) が limit を超える最小の正の整数 n を返す。

    最小の n は、小さい素数から順に使い、指数が広義単調減少になる。
    その形の n を小さい順に取り出し、最初に条件を満たしたものを返す。
    """
    primes = [2]
    heap = [(1, ())]  # (n, 各素数の指数)
    seen = {1}
    while True:
        n, exps = heapq.heappop(heap)
        if solve(n) > limit:
            return n
        if len(exps) == len(primes):
            primes.append(next_prime(primes[-1]))
        # 指数の並びを保ったまま、素数を1つ掛ける
        for i in range(len(exps) + 1):
            e = exps[i] if i < len(exps) else 0
            if i > 0 and exps[i - 1] <= e:
                continue
            m = n * primes[i]
            if m not in seen:
                seen.add(m)
                heapq.heappush(heap, (m, exps[:i] + (e + 1,) + exps[i + 1 :]))


def test_example():
    b = solve(4)
    expected = 3
    assert b == expected


def test_tema():
    b = find_min_n(1000)
    expected = 180180
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = find_min_n(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
