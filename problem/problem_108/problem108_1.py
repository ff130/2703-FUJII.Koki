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


def first_primes(count):
    """小さい順に count 個の素数を返す。"""
    primes = []
    candidate = 2
    while len(primes) < count:
        if all(candidate % p for p in primes):
            primes.append(candidate)
        candidate += 1
    return primes


def find_min_n(limit):
    """solve(n) が limit を超える最小の正の整数 n を返す。

    最小の n は、小さい素数から順に使い、指数が広義単調減少になる。
    その形の n だけを、暫定の最小値で枝刈りしながら探索する。
    """
    # 異なる素数を k 個掛けた数の解の個数は (3^k + 1) / 2
    k = 0
    while (3**k + 1) // 2 <= limit:
        k += 1
    primes = first_primes(k)

    best = 1
    for p in primes:
        best *= p

    def search(index, n, divisors, max_e):
        nonlocal best
        if (divisors + 1) // 2 > limit:
            best = min(best, n)
            return
        if index == k:
            return
        for e in range(1, max_e + 1):
            n *= primes[index]
            if n >= best:
                break
            search(index + 1, n, divisors * (2 * e + 1), e)

    # 2 の指数の上限は、best による枝刈りで決まる
    search(0, 1, 1, best.bit_length())
    return best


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
