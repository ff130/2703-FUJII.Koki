from array import array
from itertools import compress


def solve(N=40000000, L=25):
    # 素数のふるい
    sieve = bytearray([1]) * N
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, N, i)))
    primes = list(compress(range(N), sieve))

    # 最大素因数(小さい素数から順に上書きする)
    lpf = array("I", bytes(4 * N))
    for p in primes:
        lpf[p::p] = array("I", [p]) * len(range(p, N, p))

    def phi(n):
        r = n
        while n > 1:
            q = lpf[n]
            r = r // q * (q - 1)
            n //= q
            while n % q == 0:
                n //= q
        return r

    # lens[n] = n から始まる数列の長さ(0 は未計算)
    lens = bytearray(N)
    lens[1] = 1
    total = 0
    for p in primes:
        path = []
        n = p - 1
        while not lens[n]:
            path.append(n)
            n = phi(n)
        k = lens[n]
        for m in reversed(path):
            k += 1
            lens[m] = k
        if k + 1 == L:
            total += p
    return total


def test_example():
    b = solve(19, 4)
    expected = 12
    assert b == expected


def test_tema():
    b = solve(40000000, 25)
    expected = 1677366278943
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(40000000, 25)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
