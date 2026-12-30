def solve(digits, k):
    # 先頭から1桁ずつ決める。残り n 個なら、先頭が同じ並びは (n-1)! 通り
    remaining = sorted(digits)
    n = len(remaining)
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i
    index = k - 1  # 0 始まりの順位
    result = []
    while remaining:
        q, index = divmod(index, fact[len(remaining) - 1])
        result.append(remaining.pop(q))
    return "".join(result)


def test_example():
    cases = [("012", 1, "012"), ("012", 2, "021"), ("012", 3, "102"), ("012", 4, "120"), ("012", 6, "210")]
    for digits, k, expected in cases:
        b = solve(digits, k)
        assert b == expected


def test_tema():
    b = solve("0123456789", 1000000)
    expected = "2783915460"
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve("0123456789", 1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
