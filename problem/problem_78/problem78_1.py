def _pentagonals(limit):
    """一般化五角数 g_k と符号の組を、g_k <= limit の範囲で列挙する。"""
    result = []
    k = 1
    while True:
        g1 = k * (3 * k - 1) // 2
        if g1 > limit:
            break
        sign = 1 if k % 2 == 1 else -1
        result.append((g1, sign))
        g2 = k * (3 * k + 1) // 2
        if g2 <= limit:
            result.append((g2, sign))
        k += 1
    return result


def _partitions(n, mod=None):
    """五角数定理の漸化式で p(0..n) を計算する(mod 指定時は余りで計算)。"""
    pents = _pentagonals(n)
    p = [0] * (n + 1)
    p[0] = 1
    for i in range(1, n + 1):
        total = 0
        for g, sign in pents:
            if g > i:
                break
            total += sign * p[i - g]
        p[i] = total % mod if mod else total
    return p


def solve(n):
    """n 枚のコインを山に分ける方法の数 p(n) をそのまま返す。"""
    return _partitions(n)[n]


def find_min_divisible(m):
    """p(n) が m で割り切れる最小の正の整数 n を返す。"""
    p = [1]
    n = 0
    pents = []
    k = 1
    while True:
        n += 1
        # 必要な一般化五角数を n に合わせて追加する
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n:
                break
            sign = 1 if k % 2 == 1 else -1
            pents.append((g1, sign))
            pents.append((k * (3 * k + 1) // 2, sign))
            k += 1
        total = 0
        for g, sign in pents:
            if g > n:
                break
            total += sign * p[n - g]
        total %= m
        p.append(total)
        if total == 0:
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
