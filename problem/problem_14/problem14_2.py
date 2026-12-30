def solve(m, cache=None):
    """m から 1 までのコラッツ数列の項数(m と 1 を含む)を返す。

    cache は、添字の数からの項数を入れたリスト(未計算は 0)。
    """
    steps = 0
    n = m
    while n != 1:
        if cache is not None and n < len(cache) and cache[n]:
            return steps + cache[n]
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps + 1


def longest_start(limit):
    """1 <= m < limit のうち solve(m) が最大となる m を返す。"""
    cache = [0] * limit
    best_m, best_len = 1, 0
    for m in range(1, limit):
        length = solve(m, cache)
        cache[m] = length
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
