def _pentagonal_terms(limit):
    """一般化五角数(昇順)と符号の組を、limit 以下の範囲で返す。"""
    terms = []
    k = 1
    while True:
        g1 = k * (3 * k - 1) // 2
        if g1 > limit:
            break
        sign = 1 if k % 2 == 1 else -1
        terms.append((g1, sign))
        g2 = k * (3 * k + 1) // 2
        if g2 <= limit:
            terms.append((g2, sign))
        k += 1
    return terms


def _partition_step(p, i, terms, mod=None):
    """五角数定理で p(i) を p(0..i-1) から求める。"""
    total = 0
    for g, sign in terms:
        if g > i:
            break
        total += sign * p[i - g]
    return total % mod if mod else total


def solve(n):
    """n 枚のコインを山に分ける方法の数 p(n) を整数のまま返す。"""
    terms = _pentagonal_terms(n)
    p = [1]
    for i in range(1, n + 1):
        p.append(_partition_step(p, i, terms))
    return p[n]


def find_min_divisible(m):
    """p(n) が m で割り切れる最小の正の整数 n を返す。"""
    limit = 1000
    p = [1]
    terms = _pentagonal_terms(limit)
    n = 0
    while True:
        n += 1
        if n > limit:
            limit *= 2
            terms = _pentagonal_terms(limit)
        value = _partition_step(p, n, terms, m)
        p.append(value)
        if value == 0:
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
