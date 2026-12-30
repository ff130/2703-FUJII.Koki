from math import comb


def eulerian(n, k):
    # A(m, j): m 個の異なる文字の並べ方のうち、上昇(左隣より後ろ)がちょうど j か所のものの数
    # 漸化式 A(m, j) = (j + 1) A(m-1, j) + (m - j) A(m-1, j-1)
    row = [1]  # m = 1 のとき A(1, 0) = 1
    for m in range(2, n + 1):
        new = [0] * m
        for j in range(m):
            if j < len(row):
                new[j] += (j + 1) * row[j]
            if j >= 1:
                new[j] += (m - j) * row[j - 1]
        row = new
    return row[k] if k < len(row) else 0


def solve(n):
    # 文字の選び方 C(26, n) × 上昇がちょうど1か所の並べ方 A(n, 1)
    return comb(26, n) * eulerian(n, 1)


def test_example():
    b = solve(3)
    expected = 10400
    assert b == expected


def test_tema():
    b = max(solve(n) for n in range(1, 27))
    expected = 409511334375
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = max(solve(n) for n in range(1, 27))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
