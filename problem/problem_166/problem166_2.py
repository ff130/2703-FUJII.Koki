from collections import Counter, defaultdict
from itertools import product


def solve(m=9):
    """0〜m で埋めた 4x4 の格子のうち、行・列・2本の対角線の和がすべて等しいものの数。

    上半分 (1, 2 行目) と下半分 (3, 4 行目) に分け、突き合わせて数える。
    上半分の特徴: 1〜3 列目の列和、主対角線の上側 g11+g22、副対角線の上側 g14+g23。
    下半分は上下反転すると上半分と同じ形になり、主・副の対角線の役割が入れ替わる。
    """
    rows_by_sum = defaultdict(list)
    for row in product(range(m + 1), repeat=4):
        rows_by_sum[sum(row)].append(row)

    total = 0
    for s, rows in rows_by_sum.items():
        half = Counter(
            (a + e, b + f, c + g, a + f, d + g)
            for a, b, c, d in rows
            for e, f, g, h in rows
        )
        for (c1, c2, c3, main, anti), cnt in half.items():
            # 下半分(反転後)は列和が s - 列和、主対角線側が s - anti、副対角線側が s - main
            pair = half.get((s - c1, s - c2, s - c3, s - anti, s - main), 0)
            total += cnt * pair
    return total


def test_example():
    b = solve(1)
    expected = 34
    assert b == expected
    b = solve(2)
    expected = 621
    assert b == expected
    b = solve(3)
    expected = 5400
    assert b == expected


def test_tema():
    b = solve(9)
    expected = 7130034
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(9)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
