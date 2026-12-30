def prime_table(limit):
    """0..limit-1 の素数判定表"""
    t = bytearray([1]) * max(limit, 2)
    t[0] = t[1] = 0
    i = 2
    while i * i < limit:
        if t[i]:
            t[i * i :: i] = bytes(len(range(i * i, len(t), i)))
        i += 1
    return t[:limit]


def count_direct(N):
    """n ごとに解 (u, v) を直接数える(小さい N の検証用)
    y = u, x = u + d, z = u - d, v = 4d - u とすると n = u * v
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
    t = prime_table(N)
    # 4 で割って 3 余る素数 p
    result = t[3::4].count(1)
    # 4 * (1 または奇素数), 16 * (1 または奇素数)
    for k in (4, 16):
        m = (N - 1) // k  # k * p < N となる p の最大値
        if m >= 1:
            result += 1 + t[3 : m + 1].count(1)
    return result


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
