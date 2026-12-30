LIMIT = 10**6


FACT = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
# 0〜999 の桁の階乗の和(先頭の0なし / 3桁にそろえた先頭の0あり)
PLAIN = [sum(FACT[int(c)] for c in str(i)) for i in range(1000)]
PADDED = [sum(FACT[int(c)] for c in f"{i:03d}") for i in range(1000)]

_cache = {}


def digit_fact_sum(x):
    s = 0
    while x >= 1000:
        s += PADDED[x % 1000]
        x //= 1000
    return s + PLAIN[x]


def solve(n):
    cache = _cache
    path = []
    index = {}
    x = n
    while x not in cache and x not in index:
        index[x] = len(path)
        path.append(x)
        x = digit_fact_sum(x)
    m = len(path)
    if x in cache:
        base = cache[x]
        for i, v in enumerate(path):
            cache[v] = m - i + base
    else:
        # ループの開始位置 j より前は m - i、ループ内はループの長さ m - j
        j = index[x]
        for i, v in enumerate(path):
            cache[v] = m - min(i, j)
    return cache[n]


def count_sixty(limit=LIMIT):
    return sum(1 for n in range(1, limit) if solve(n) == 60)


def test_example():
    b = solve(69)
    expected = 5
    assert b == expected
    b = solve(78)
    expected = 4
    assert b == expected
    b = solve(540)
    expected = 2
    assert b == expected
    b = solve(169)
    expected = 3
    assert b == expected
    b = max(solve(n) for n in range(1, LIMIT))
    expected = 60
    assert b == expected


def test_tema():
    b = count_sixty()
    expected = 402
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = count_sixty()
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
