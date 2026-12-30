TEMA_TEXT = """\
75
95 64
17 47 82
18 35 87 10
20 04 82 47 65
19 01 23 75 03 34
88 02 77 73 07 63 67
99 65 04 28 06 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 04 68 89 53 67 30 73 16 69 87 40 31
04 62 98 27 23 09 70 98 73 93 38 53 60 04 23
"""

TEMA = [[int(x) for x in line.split()] for line in TEMA_TEXT.splitlines()]


def solve(tri):
    # 下の行から上へ、各位置から最下段までの最大和を畳み込む
    best = list(tri[-1])
    for row in reversed(tri[:-1]):
        best = [v + max(best[j], best[j + 1]) for j, v in enumerate(row)]
    return best[0]


def test_example():
    b = solve([[3], [7, 4], [2, 4, 6], [8, 5, 9, 3]])
    expected = 23
    assert b == expected


def test_tema():
    b = solve(TEMA)
    expected = 1074
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(TEMA)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
