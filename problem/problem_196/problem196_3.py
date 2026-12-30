from math import isqrt


def _primes_upto(m):
    """m 以下の素数のリスト。"""
    s = bytearray([1]) * (m + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, isqrt(m) + 1):
        if s[i]:
            s[i * i :: i] = bytes((m - i * i) // i + 1)
    return [i for i in range(2, m + 1) if s[i]]


def _first(r):
    """r 行目の左端の数。"""
    return r * (r - 1) // 2 + 1


def solve(n):
    top, bottom = n - 2, n + 2
    lo = _first(max(1, top))
    hi = _first(bottom + 1)  # [lo, hi) を篩う
    size = hi - lo
    isp = bytearray([1]) * size
    for p in _primes_upto(isqrt(hi)):
        s = max(p * p, (lo + p - 1) // p * p) - lo
        if s < size:
            isp[s::p] = bytes((size - 1 - s) // p + 1)
    if lo == 1:
        isp[0] = 0

    # grid[k][c]: (top + k) 行目の c 列目が素数なら 1。両端に 0 の番兵を置く
    width = bottom + 2
    grid = []
    for r in range(top, bottom + 1):
        g = bytearray(width)
        if r >= 1:
            a = _first(r) - lo
            g[1 : r + 1] = isp[a : a + r]
        grid.append(g)

    def count(k, c):
        """grid[k][c] の周り8マスにある素数の個数。"""
        u, m, d = grid[k - 1], grid[k], grid[k + 1]
        return (
            u[c - 1] + u[c] + u[c + 1]
            + m[c - 1] + m[c + 1]
            + d[c - 1] + d[c] + d[c + 1]
        )

    # 中央の3行(k = 1, 2, 3)の素数について、隣接素数が2個以上か(=中心になれるか)
    center = [None, {}, {}, {}]
    for k in (1, 2, 3):
        g = grid[k]
        c = g.find(1, 1)
        while c != -1:
            if count(k, c) >= 2:
                center[k][c] = True
            c = g.find(1, c + 1)

    total = 0
    base = _first(n) - 1
    g = grid[2]
    c = g.find(1, 1)
    while c != -1:
        ok = c in center[2]
        if not ok:
            for k in (1, 2, 3):
                row = grid[k]
                for cc in (c - 1, c, c + 1):
                    if (k != 2 or cc != c) and row[cc] and cc in center[k]:
                        ok = True
                        break
                if ok:
                    break
        if ok:
            total += base + c
        c = g.find(1, c + 1)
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
