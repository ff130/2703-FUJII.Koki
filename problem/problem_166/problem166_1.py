from collections import defaultdict
from itertools import product


def solve(m=9):
    """0〜m の数で埋めた 4x4 の格子のうち、行・列・対角線の和がすべて等しいものの数。

    上2行 (r1, r2) と下2行 (r3, r4) に分けて突き合わせる。
    2行の組の特徴量 key = (列和1, 列和2, 列和3, r1[0]+r2[1], r1[3]+r2[2])。
    下2行は上下を反転して (r4, r3) として同じ表を使う。
    """
    rows_by_sum = defaultdict(list)
    for row in product(range(m + 1), repeat=4):
        rows_by_sum[sum(row)].append(row)

    total = 0
    for s, rows in rows_by_sum.items():
        table = defaultdict(int)
        for a, b, c, d in rows:
            for e, f, g, h in rows:
                table[(a + e, b + f, c + g, a + f, d + g)] += 1
        for (c1, c2, c3, dg, ad), cnt in table.items():
            other = table.get((s - c1, s - c2, s - c3, s - ad, s - dg))
            if other:
                total += cnt * other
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
