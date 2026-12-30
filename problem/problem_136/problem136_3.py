def is_prime_table(limit):
    """添字 0..limit-1 の素数判定表(bytearray)"""
    size = max(limit, 2)
    t = bytearray([1]) * size
    t[0] = t[1] = 0
    for i in range(2, int(size ** 0.5) + 1):
        if t[i]:
            t[i * i :: i] = bytes(len(range(i * i, size, i)))
    return t[:limit]


def count_direct(N):
    """n ごとに解の個数を直接数える(小さい N の検証用)
    y = u, x = u + d, z = u - d, v = 4d - u とおくと n = u * v
    条件: u + v ≡ 0 (mod 4), 0 < v < 3u
    """
    cnt = [0] * N
    for v in range(1, N):
        u = v // 3 + 1
        u += (-(u + v)) % 4
        while u * v < N:
            cnt[u * v] += 1
            u += 4
    return cnt[1:].count(1)


def solve(N):
    t = is_prime_table(N)
    # n = p(4 で割って 3 余る素数)
    total = t[3::4].count(1)
    # n = 4p, 16p(p は奇素数)と n = 4, 16
    for k in (4, 16):
        m = (N - 1) // k
        if m >= 1:
            total += 1 + t[3 : m + 1].count(1)
    return total


def test_example():
    b = solve(100)
    expected = 25
    assert b == expected


def test_tema():
    b = solve(50000000)
    expected = 2544559
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(50000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
