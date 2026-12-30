from collections import defaultdict


def solve(k):
    """桁の並べ替えで得られる立方数がちょうど k 個ある、最小の立方数を返す。

    立方数を桁数ごとに区切り、並べ替えた桁の文字列で分類する。
    ある桁数の立方数をすべて分類し終えてから、ちょうど k 個の組を探す。
    先頭が 0 になる並べ替えは桁数が変わるので、同じ桁数の中だけで数えれば除外される。
    """
    n = 1
    digits = 1
    while True:
        groups = defaultdict(list)
        upper = 10 ** digits
        while n ** 3 < upper:
            cube = n ** 3
            groups["".join(sorted(str(cube)))].append(cube)
            n += 1
        found = [g[0] for g in groups.values() if len(g) == k]
        if found:
            return min(found)
        digits += 1


def test_example():
    b = solve(3)
    expected = 41063625
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 127035954683
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
