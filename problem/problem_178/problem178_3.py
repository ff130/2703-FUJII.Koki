def solve(n):
    """10^n 未満のパンデジタルなステップ数の個数を返す。

    状態 (最後の数字 d, 現れた数字の集合 mask) ごとの個数を辞書で持ち、
    桁を1つずつ伸ばす。各桁数で mask が全数字になった個数を合計する。
    """
    full = (1 << 10) - 1
    dp = {(d, 1 << d): 1 for d in range(1, 10)}  # 先頭は 0 以外
    total = 0
    for _ in range(n - 1):
        ndp = {}
        for (d, mask), c in dp.items():
            for nd in (d - 1, d + 1):
                if 0 <= nd <= 9:
                    key = (nd, mask | (1 << nd))
                    ndp[key] = ndp.get(key, 0) + c
        dp = ndp
        total += sum(c for (_, mask), c in dp.items() if mask == full)
    return total


def test_example():
    for arg, expected in [(10, 1), (11, 4), (12, 18)]:
        b = solve(arg)
        assert b == expected


def test_tema():
    b = solve(40)
    expected = 126461847755
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(40)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
