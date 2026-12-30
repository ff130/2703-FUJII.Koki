def primes_upto(n):
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(2, n + 1) if sieve[i]]


def solve(n, limit):
    if limit < 1:
        return 0
    primes = primes_upto(n)
    if not primes:
        return 1
    # 素数を大きい順に処理し、最後に残る素数 2 の指数は bit_length で一括して数える
    primes.sort(reverse=True)
    has_two = primes[-1] == 2
    body = primes[:-1] if has_two else primes
    total = 0
    # スタックの要素: (次に使う素数の位置, limit // これまでの積)
    stack = [(0, limit)]
    m = len(body)
    while stack:
        idx, rest = stack.pop()
        if idx == m:
            total += rest.bit_length() if has_two else 1
            continue
        p = body[idx]
        r = rest
        while r >= 1:
            stack.append((idx + 1, r))
            r //= p
    return total


def test_example():
    b = solve(5, 10**8)
    expected = 1105
    assert b == expected


def test_tema():
    b = solve(100, 10**9)
    expected = 2944730
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100, 10**9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
