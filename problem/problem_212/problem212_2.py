def make_cuboids(n):
    total = 6 * n
    s = [0] * (total + 1)
    for k in range(1, total + 1):
        if k <= 55:
            s[k] = (100003 - 200003 * k + 300007 * k * k * k) % 1000000
        else:
            s[k] = (s[k - 24] + s[k - 55]) % 1000000
    result = []
    for i in range(1, n + 1):
        b = 6 * i
        x0, y0, z0 = s[b - 5] % 10000, s[b - 4] % 10000, s[b - 3] % 10000
        dx, dy, dz = 1 + s[b - 2] % 399, 1 + s[b - 1] % 399, 1 + s[b] % 399
        result.append((x0, x0 + dx, y0, y0 + dy, z0, z0 + dz))
    return result


def length_of_union(intervals):
    """区間 (a, b) の集合の和集合の長さ。"""
    intervals = sorted(intervals)
    total = 0
    cur_a, cur_b = intervals[0]
    for a, b in intervals[1:]:
        if a > cur_b:
            total += cur_b - cur_a
            cur_a, cur_b = a, b
        elif b > cur_b:
            cur_b = b
    return total + cur_b - cur_a


def area_of_union(rects):
    """長方形 (x1, x2, y1, y2) の集合の和集合の面積。"""
    if len(rects) == 1:
        x1, x2, y1, y2 = rects[0]
        return (x2 - x1) * (y2 - y1)
    xs = sorted({v for r in rects for v in r[:2]})
    area = 0
    for a, b in zip(xs, xs[1:]):
        ivs = [(r[2], r[3]) for r in rects if r[0] <= a and b <= r[1]]
        if ivs:
            area += length_of_union(ivs) * (b - a)
    return area


def solve(n):
    cuboids = make_cuboids(n)
    size = 200
    cells = {}
    # xy 平面をマスに分け、直方体を切り分けて各マスに入れる
    for x1, x2, y1, y2, z1, z2 in cuboids:
        for gx in range(x1 // size, (x2 - 1) // size + 1):
            ax, bx = max(x1, gx * size), min(x2, (gx + 1) * size)
            for gy in range(y1 // size, (y2 - 1) // size + 1):
                ay, by = max(y1, gy * size), min(y2, (gy + 1) * size)
                cells.setdefault((gx, gy), []).append((ax, bx, ay, by, z1, z2))

    volume = 0
    for items in cells.values():
        events = {}
        for i, c in enumerate(items):
            events.setdefault(c[4], []).append((i, 1))
            events.setdefault(c[5], []).append((i, -1))
        active = set()
        last_z = 0
        area = 0
        for z in sorted(events):
            volume += area * (z - last_z)
            for i, kind in events[z]:
                if kind == 1:
                    active.add(i)
                else:
                    active.discard(i)
            area = area_of_union([items[i][:4] for i in active]) if active else 0
            last_z = z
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
