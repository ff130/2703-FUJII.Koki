from math import comb


def solve(n):
    """和が等しいかを確かめる必要がある部分集合の対の個数を返す。

    要素数が異なる対は、第二のルールで和が異なると決まる。
    要素数がともに k の対は、小さい順に並べて i 番目どうしを比べ、
    一方が常に大きければ和が異なると決まる。
    2k 個の要素を k 個ずつに分ける対は C(2k, k) / 2 通りあり、
    そのうち一方が常に大きいものは、カタラン数 C(2k, k) / (k + 1) 通りある。
    """
    total = 0
    for k in range(1, n // 2 + 1):
        splits = comb(2 * k, k)
        total += comb(n, 2 * k) * (splits // 2 - splits // (k + 1))
    return total


def test_example():
    b = solve(4)
    expected = 1
    assert b == expected

    b = solve(7)
    expected = 70
    assert b == expected


def test_tema():
    b = solve(12)
    expected = 21384
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(12)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
