def first_primes(k):
    """小さい方から k 個の素数を返す。"""
    primes = []
    candidate = 2
    while len(primes) < k:
        if all(candidate % p for p in primes):
            primes.append(candidate)
        candidate += 1
    return primes


def solve(m):
    """1/x + 1/y = 1/n の異なる解の個数が m を超える、最小の n を返す。

    (x - n)(y - n) = n^2 より、解の個数は (d(n^2) + 1) / 2 である(d は約数の個数)。
    n = Π p_i^e_i なら d(n^2) = Π (2 e_i + 1) なので、最小の n では
    小さい素数から順に使い、指数は e_1 >= e_2 >= ... となる。
    """
    need = 2 * m  # 解の個数 > m は、d(n^2) >= 2m と同値

    # 指数がすべて 1 なら d(n^2) = 3^k。3^k >= need となる k 個の素数で足りる
    k = 0
    while 3**k < need:
        k += 1
    primes = first_primes(k)

    best = 1  # 条件を満たすことが分かっている n の最小値
    for p in primes:
        best *= p

    def search(i, n, divisors, max_exp):
        nonlocal best
        if divisors >= need:
            best = min(best, n)
            return
        if i == k:
            return
        for e in range(1, max_exp + 1):
            n *= primes[i]
            if n >= best:
                break
            search(i + 1, n, divisors * (2 * e + 1), e)

    search(0, 1, 1, best.bit_length())
    return best


def test_example():
    b = solve(100)
    expected = 1260
    assert b == expected


def test_tema():
    b = solve(4000000)
    expected = 9350130049860600
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(4000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
