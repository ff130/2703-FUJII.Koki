def solve(n):
    # 動的計画法: 状態は「0, 1, A のうち、すでに現れたもの」のビット集合(0〜7)
    # 数字 0 → ビット1、数字 1 → ビット2、数字 A → ビット4、その他 13 種 → 変化なし
    special = {0: 1, 1: 2, 10: 4}
    full = 7
    dp = [0] * 8
    # 1桁目: 先頭は 0 以外
    for d in range(1, 16):
        dp[special.get(d, 0)] += 1
    total = dp[full]
    for _ in range(2, n + 1):
        nxt = [0] * 8
        for mask, cnt in enumerate(dp):
            if cnt == 0:
                continue
            nxt[mask] += cnt * 13
            for bit in special.values():
                nxt[mask | bit] += cnt
        dp = nxt
        total += dp[full]
    return format(total, "X")


def test_example():
    b = solve(3)
    expected = "4"
    assert b == expected


def test_tema():
    b = solve(16)
    expected = "3D58725572C62302"
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(16)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
