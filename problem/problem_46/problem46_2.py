def solve(N):
    if N < 9:
        return 0
    # エラトステネスの篩で N 以下の素数を判定
    is_prime = bytearray([1]) * (N + 1)
    is_prime[0] = is_prime[1] = 0
    i = 2
    while i * i <= N:
        if is_prime[i]:
            is_prime[i * i :: i] = bytearray(len(range(i * i, N + 1, i)))
        i += 1

    # 素数 p と正の整数 k について、p + 2k^2 を「表せる数」として印を付ける
    twice_squares = []
    k = 1
    while 2 * k * k < N:
        twice_squares.append(2 * k * k)
        k += 1
    representable = bytearray(N + 1)
    for p in range(2, N + 1):
        if is_prime[p]:
            for s in twice_squares:
                v = p + s
                if v > N:
                    break
                representable[v] = 1

    for n in range(9, N + 1, 2):
        if not is_prime[n] and not representable[n]:
            return n
    return 0


def test_example():
    b = solve(33)
    expected = 0
    assert b == expected


def test_tema():
    b = solve(10000)
    expected = 5777
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
