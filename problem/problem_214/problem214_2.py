from array import array
from itertools import compress


def solve(N=40000000, L=25):
    # エラトステネスのふるいで N 未満の素数を求める
    is_prime = bytearray([1]) * N
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(N**0.5) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = bytes(len(range(i * i, N, i)))
    primes = list(compress(range(N), is_prime))

    # big[n] = n の最大の素因数(小さい素数から順に上書き)
    big = array("I", bytes(4 * N))
    for p in primes:
        big[p::p] = array("I", [p]) * len(range(p, N, p))

    def phi(n):
        r = n
        while n > 1:
            q = big[n]
            r = r // q * (q - 1)
            n //= q
            while n % q == 0:
                n //= q
        return r

    # length[n] = n から始まる数列の長さ(0 は未計算)
    length = bytearray(N)
    length[1] = 1
    total = 0
    for p in primes:
        # p の数列の長さは p - 1 の数列の長さ + 1
        stack = []
        n = p - 1
        while not length[n]:
            stack.append(n)
            n = phi(n)
        k = length[n]
        while stack:
            k += 1
            length[stack.pop()] = k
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
