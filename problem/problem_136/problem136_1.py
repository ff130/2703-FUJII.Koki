def _sieve(limit):
    """limit 未満の素数判定表(bytearray)"""
    if limit < 2:
        return bytearray(max(limit, 0))
    s = bytearray([1]) * limit
    s[0] = s[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytes(len(range(i * i, limit, i)))
    return s


def brute(N):
    """n = u*v, u+v ≡ 0 (mod 4), 0 < v < 3u の組を直接数える(小さい N の検証用)"""
    cnt = [0] * N
    for v in range(1, N):
        u = v // 3 + 1
        u += (-v - u) % 4
        while u * v < N:
            cnt[u * v] += 1
            u += 4
    return sum(1 for c in cnt if c == 1)


def solve(N):
    s = _sieve(N)
    # n = p (p ≡ 3 mod 4 の素数)
    total = s[3::4].count(1)
    # n = 4p (p は奇素数)、および n = 4
    m = (N - 1) // 4  # 4p < N となる p の上限
    if m >= 1:
        total += 1  # n = 4
    if m >= 3:
        total += s[3 : m + 1].count(1)
    # n = 16p (p は奇素数)、および n = 16
    m = (N - 1) // 16
    if m >= 1:
        total += 1  # n = 16
    if m >= 3:
        total += s[3 : m + 1].count(1)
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
