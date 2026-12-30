def solve(N):
    # 小さい順に奇数を調べながら、見つかった素数を集合に加えていく
    primes = [2]
    prime_set = {2}
    for n in range(3, N + 1, 2):
        # これまでの素数で割り切れるかを試して、n が素数か判定する
        is_p = True
        for p in primes:
            if p * p > n:
                break
            if n % p == 0:
                is_p = False
                break
        if is_p:
            primes.append(n)
            prime_set.add(n)
            continue

        # n は奇合成数。n - 2k^2 が素数になる k があるか調べる
        k = 1
        while 2 * k * k < n:
            if n - 2 * k * k in prime_set:
                break
            k += 1
        else:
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
