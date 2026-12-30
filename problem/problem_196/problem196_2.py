from math import isqrt


def _small_primes(limit):
    """limit 以下の素数(エラトステネスの篩)。"""
    s = bytearray([1]) * (limit + 1)
    s[0] = 0
    if limit >= 1:
        s[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if s[i]:
            s[i * i :: i] = bytes((limit - i * i) // i + 1)
    return [i for i, v in enumerate(s) if v]


def _row_start(r):
    """r 行目の先頭の数(1列目)。"""
    return r * (r - 1) // 2 + 1


def solve(n):
    # n-2 行目から n+2 行目までの素数表を、区間篩で作る
    r_first = max(1, n - 2)
    r_last = n + 2
    lo = _row_start(r_first)
    hi = _row_start(r_last + 1)  # 半開区間 [lo, hi)
    size = hi - lo
    flag = bytearray([1]) * size
    for p in _small_primes(isqrt(hi - 1)):
        s = max(p * p, -(-lo // p) * p) - lo
        if s < size:
            flag[s::p] = bytes((size - 1 - s) // p + 1)
    if lo == 1:
        flag[0] = 0

    # 各行を、左右に 0 を1つずつ足した配列にする(列 c は添字 c)
    width = r_last + 2
    rows = {}
    for r in range(n - 2, n + 3):
        row = bytearray(width)
        if r >= 1:
            a = _row_start(r) - lo
            row[1 : r + 1] = flag[a : a + r]
        rows[r] = row

    def neighbors(r, c):
        out = []
        for rr in (r - 1, r, r + 1):
            row = rows[rr]
            for cc in (c - 1, c, c + 1):
                if row[cc] and (rr != r or cc != c):
                    out.append((rr, cc))
        return out

    hub = {}

    def is_hub(r, c):
        # (r, c) の素数に隣接する素数が2個以上あるか
        key = (r, c)
        if key not in hub:
            hub[key] = len(neighbors(r, c)) >= 2
        return hub[key]

    total = 0
    base = _row_start(n) - 1
    row_n = rows[n]
    c = row_n.find(1, 1)
    while c != -1:
        if is_hub(n, c) or any(is_hub(rr, cc) for rr, cc in neighbors(n, c)):
            total += base + c
        c = row_n.find(1, c + 1)
    return total


def test_example():
    for arg, expected in [(2, 5), (8, 60), (9, 37), (10000, 950007619)]:
        b = solve(arg)
        assert b == expected


def test_tema():
    b = solve(5678027) + solve(7208785)
    expected = 322303240771079935
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5678027) + solve(7208785)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
