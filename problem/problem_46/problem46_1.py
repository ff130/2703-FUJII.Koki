def solve(N):
    if N < 2:
        return 0
    # エラトステネスの篩で N 以下の素数を判定
    is_prime = [True] * (N + 1)
    is_prime[0] = is_prime[1] = False
    i = 2
    while i * i <= N:
        if is_prime[i]:
            for j in range(i * i, N + 1, i):
                is_prime[j] = False
        i += 1

    for n in range(9, N + 1, 2):
        if is_prime[n]:
            continue
        k = 1
        found = False
        while 2 * k * k < n:
            if is_prime[n - 2 * k * k]:
                found = True
                break
            k += 1
        if not found:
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
