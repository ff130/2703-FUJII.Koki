from functools import lru_cache


def solve(n):
    # count(rest, a, b): 直前2桁が a, b のとき、残り rest 桁の置き方の数
    @lru_cache(maxsize=None)
    def count(rest, a, b):
        if rest == 0:
            return 1
        return sum(count(rest - 1, b, c) for c in range(10 - a - b))

    # 先頭の2桁 (a, b) は a が 1〜9、b が 0〜9。2桁だけでは3桁の和の制約はかからない
    if n == 1:
        return 9
    return sum(count(n - 2, a, b) for a in range(1, 10) for b in range(10))


def test_example():
    for n, expected in [(3, 165), (4, 990), (5, 5445)]:
        b = solve(n)
        assert b == expected


def test_tema():
    b = solve(20)
    expected = 378158756814587
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(20)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
