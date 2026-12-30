def generate_cuboids(n):
    m = 6 * n
    s = [0] * (m + 1)
    for k in range(1, m + 1):
        if k <= 55:
            s[k] = (100003 - 200003 * k + 300007 * k ** 3) % 1000000
        else:
            s[k] = (s[k - 24] + s[k - 55]) % 1000000
    cuboids = []
    for i in range(1, n + 1):
        x0 = s[6 * i - 5] % 10000
        y0 = s[6 * i - 4] % 10000
        z0 = s[6 * i - 3] % 10000
        dx = 1 + s[6 * i - 2] % 399
        dy = 1 + s[6 * i - 1] % 399
        dz = 1 + s[6 * i] % 399
        cuboids.append((x0, x0 + dx, y0, y0 + dy, z0, z0 + dz))
    return cuboids


def union_area(rects):
    """長方形 (x1, x2, y1, y2) の集合の和集合の面積。"""
    if not rects:
        return 0
    if len(rects) == 1:
        x1, x2, y1, y2 = rects[0]
        return (x2 - x1) * (y2 - y1)
    xs = sorted({v for r in rects for v in (r[0], r[1])})
    area = 0
    for a, b in zip(xs, xs[1:]):
        ivs = sorted((r[2], r[3]) for r in rects if r[0] <= a and b <= r[1])
        if not ivs:
            continue
        total = 0
        cs, ce = ivs[0]
        for s, e in ivs[1:]:
            if s > ce:
                total += ce - cs
                cs, ce = s, e
            elif e > ce:
                ce = e
        total += ce - cs
        area += total * (b - a)
    return area


def solve(n):
    cuboids = generate_cuboids(n)
    block = 200
    columns = {}
    for x1, x2, y1, y2, z1, z2 in cuboids:
        for bx in range(x1 // block, (x2 - 1) // block + 1):
            cx1 = max(x1, bx * block)
            cx2 = min(x2, (bx + 1) * block)
            for by in range(y1 // block, (y2 - 1) // block + 1):
                cy1 = max(y1, by * block)
                cy2 = min(y2, (by + 1) * block)
                columns.setdefault((bx, by), []).append((cx1, cx2, cy1, cy2, z1, z2))

    volume = 0
    for items in columns.values():
        # z 方向に掃引し、各区間で xy 平面の和集合の面積を掛ける
        events = {}
        for idx, c in enumerate(items):
            events.setdefault(c[4], []).append((idx, True))
            events.setdefault(c[5], []).append((idx, False))
        active = set()
        prev_z = None
        area = 0
        for z in sorted(events):
            if prev_z is not None:
                volume += area * (z - prev_z)
            for idx, start in events[z]:
                if start:
                    active.add(idx)
                else:
                    active.discard(idx)
            area = union_area([items[i][:4] for i in active])
            prev_z = z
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
