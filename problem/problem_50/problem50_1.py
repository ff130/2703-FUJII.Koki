def solve(n):
    # エラトステネスのふるいで n 未満の素数を求める
    sieve = bytearray([1]) * n
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n, i)))
    primes = [i for i in range(n) if sieve[i]]

    # 累積和: prefix[k] = p_1 + ... + p_k
    prefix = [0]
    for p in primes:
        prefix.append(prefix[-1] + p)

    # 和が n 未満になりうる最大の項数(2 から始めたときが最小の和)
    max_len = 0
    while max_len + 1 < len(prefix) and prefix[max_len + 1] < n:
        max_len += 1

    # 項数の大きい順に調べ、最初に見つかった項数で最小の素数を返す
    for length in range(max_len, 0, -1):
        i = 0
        while i + length < len(prefix):
            s = prefix[i + length] - prefix[i]
            if s >= n:
                break
            if sieve[s]:
                return s  # 開始位置が小さいほど和は小さいので、これが最小
            i += 1
    return None


def test_example():
    b = solve(100)
    expected = 41
    assert b == expected

    b = solve(1000)
    expected = 953
    assert b == expected


def test_tema():
    b = solve(1000000)
    expected = 997651
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
