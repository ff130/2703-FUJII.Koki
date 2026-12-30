_cache = {1: 1}


def solve(m):
    """m から 1 までのコラッツ数列の項数(m と 1 を含む)を返す。"""
    path = []
    n = m
    while n not in _cache:
        path.append(n)
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    length = _cache[n]
    for x in reversed(path):
        length += 1
        _cache[x] = length
    return _cache[m]


def longest_start(limit):
    """1 <= m < limit のうち solve(m) が最大となる m を返す。"""
    best_m, best_len = 1, 1
    for m in range(1, limit):
        length = solve(m)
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
