def solve(m, cache=None):
    """m から 1 までのコラッツ数列の項数(m と 1 を含む)を返す。

    cache は、添字の数からの項数を入れたリスト(未計算は 0)。
    計算の途中で通った、cache の範囲内の数の項数も書き込む。
    """
    path = []
    n = m
    size = len(cache) if cache is not None else 0
    while n != 1:
        if n < size and cache[n]:
            break
        path.append(n)
        n = (n >> 1) if n & 1 == 0 else 3 * n + 1
    length = cache[n] if n < size and cache[n] else 1
    for x in reversed(path):
        length += 1
        if x < size:
            cache[x] = length
    return length


def longest_start(limit):
    """1 <= m < limit のうち solve(m) が最大となる m を返す。

    m < limit // 2 なら 2m も範囲内で、2m の項数は m より 1 多いので、
    最大となる m は limit // 2 以上にある。
    """
    cache = [0] * limit
    if limit > 1:
        cache[1] = 1
    best_m, best_len = 1, 1
    for m in range(max(1, limit // 2), limit):
        length = solve(m, cache)
        if length > best_len:
            best_m, best_len = m, length
    return best_m


def test_example():
    b = solve(13)
    expected = 10
    assert b == expected


def test_tema():
    b = longest_start(1000000)
    expected = 837799
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = longest_start(1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
