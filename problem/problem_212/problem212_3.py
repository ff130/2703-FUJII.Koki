def build_cuboids(n):
    m = 6 * n
    s = [0] * (m + 1)
    for k in range(1, m + 1):
        if k <= 55:
            s[k] = (100003 - 200003 * k + 300007 * k ** 3) % 1000000
        else:
            s[k] = (s[k - 24] + s[k - 55]) % 1000000
    cuboids = []
    for i in range(1, n + 1):
        j = 6 * i
        x0, y0, z0 = s[j - 5] % 10000, s[j - 4] % 10000, s[j - 3] % 10000
        dx, dy, dz = 1 + s[j - 2] % 399, 1 + s[j - 1] % 399, 1 + s[j] % 399
        cuboids.append((x0, x0 + dx, y0, y0 + dy, z0, z0 + dz))
    return cuboids


def merged_length(intervals):
    """区間の和集合の長さ。"""
    intervals.sort()
    total = 0
    lo, hi = intervals[0]
    for a, b in intervals[1:]:
        if a > hi:
            total += hi - lo
            lo, hi = a, b
        elif b > hi:
            hi = b
    return total + hi - lo


def merged_area(rects):
    """長方形 (x1, x2, y1, y2) の和集合の面積。"""
    if len(rects) == 1:
        x1, x2, y1, y2 = rects[0]
        return (x2 - x1) * (y2 - y1)
    xs = sorted({v for r in rects for v in (r[0], r[1])})
    area = 0
    for a, b in zip(xs, xs[1:]):
        ivs = [(r[2], r[3]) for r in rects if r[0] <= a and b <= r[1]]
        if ivs:
            area += merged_length(ivs) * (b - a)
    return area


def solve(n):
    cuboids = build_cuboids(n)
    w = 200
    columns = {}
    # xy 平面を w×w のマスに分け、直方体を境界で切って各マスの柱に入れる
    for x1, x2, y1, y2, z1, z2 in cuboids:
        for gx in range(x1 // w, (x2 - 1) // w + 1):
            ax, bx = max(x1, gx * w), min(x2, gx * w + w)
            for gy in range(y1 // w, (y2 - 1) // w + 1):
                ay, by = max(y1, gy * w), min(y2, gy * w + w)
                columns.setdefault((gx, gy), []).append((ax, bx, ay, by, z1, z2))

    volume = 0
    for items in columns.values():
        # 柱の中を z 方向に掃引する
        events = {}
        for i, c in enumerate(items):
            events.setdefault(c[4], []).append((i, True))
            events.setdefault(c[5], []).append((i, False))
        active = set()
        prev = 0
        area = 0
        for z in sorted(events):
            volume += area * (z - prev)
            for i, start in events[z]:
                if start:
                    active.add(i)
                else:
                    active.discard(i)
            area = merged_area([items[i][:4] for i in active]) if active else 0
            prev = z
    return volume


def test_example():
    b = solve(1)
    expected = 1942416
    assert b == expected
    b = solve(100)
    expected = 723581599
    assert b == expected


def test_tema():
    b = solve(50000)
    expected = 328968937309
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(50000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
