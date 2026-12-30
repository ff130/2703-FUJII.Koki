def solve(n):
    # エラトステネスのふるいで n 未満の素数を求める
    is_prime = bytearray([1]) * n
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = bytearray(len(range(i * i, n, i)))
    primes = [i for i in range(n) if is_prime[i]]

    # 累積和: prefix[k] は小さい方から k 個の素数の和
    prefix = [0]
    for p in primes:
        prefix.append(prefix[-1] + p)

    # 和が n 未満に収まりうる最大の項数(2 から足し始めたときが最小の和)
    max_len = 0
    while max_len + 1 < len(prefix) and prefix[max_len + 1] < n:
        max_len += 1

    # 項数の多い順に調べ、最初に見つかった素数を返す
    for length in range(max_len, 0, -1):
        for i in range(len(prefix) - length):
            s = prefix[i + length] - prefix[i]
            if s >= n:
                break
            if is_prime[s]:
                return s  # 開始位置が小さいほど和は小さいので、これが最小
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
