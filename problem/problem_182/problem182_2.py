from math import gcd


def solve(p, q):
    # 素数 r を法として m^e ≡ m を満たす m の個数は 1 + gcd(e-1, r-1)。
    # 中国剰余定理より、法 n = pq での個数は p 側と q 側の個数の積。
    phi = (p - 1) * (q - 1)
    best = None
    total = 0
    for e in range(2, phi):
        if gcd(e, phi) != 1:
            continue
        count = (1 + gcd(e - 1, p - 1)) * (1 + gcd(e - 1, q - 1))
        if best is None or count < best:
            best = count
            total = e
        elif count == best:
            total += e
    return total


def test_example():
    b = solve(19, 37)
    expected = 17766
    assert b == expected
    b = solve(5, 7)
    expected = 34
    assert b == expected
    b = solve(7, 11)
    expected = 228
    assert b == expected


def test_tema():
    b = solve(1009, 3643)
    expected = 399788195976
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1009, 3643)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
