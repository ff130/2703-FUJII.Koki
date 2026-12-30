def _generalized_pentagonals(limit):
    """limit 以下の一般化五角数を昇順に、符号と組にして返す。"""
    out = []
    k = 1
    while True:
        a = k * (3 * k - 1) // 2
        if a > limit:
            return out
        s = 1 if k & 1 else -1
        out.append((a, s))
        b = a + k  # k(3k+1)/2
        if b <= limit:
            out.append((b, s))
        k += 1


def _next_partition(p, i, pents, mod):
    """五角数定理で p(i) を求める。mod が 0 なら整数のまま。"""
    total = 0
    for g, s in pents:
        if g > i:
            break
        if s > 0:
            total += p[i - g]
        else:
            total -= p[i - g]
    return total % mod if mod else total


def solve(n):
    """n 枚のコインを山に分ける方法の数 p(n) を返す。"""
    pents = _generalized_pentagonals(n)
    p = [1]
    for i in range(1, n + 1):
        p.append(_next_partition(p, i, pents, 0))
    return p[n]


def find_min_divisible(m):
    """p(n) が m で割り切れる最小の正の整数 n を返す。"""
    limit = 1024
    pents = _generalized_pentagonals(limit)
    p = [1]
    n = 0
    while True:
        n += 1
        if n > limit:
            limit *= 2
            pents = _generalized_pentagonals(limit)
        v = _next_partition(p, n, pents, m)
        p.append(v)
        if v == 0:
            return n


def test_example():
    b = solve(5)
    expected = 7
    assert b == expected


def test_tema():
    b = find_min_divisible(10**6)
    expected = 55374
    assert b == expected
    assert solve(b) % 10**6 == 0


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = find_min_divisible(10**6)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
