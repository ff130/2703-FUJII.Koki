from math import factorial


def solve(digits, k):
    # 階乗進法: 残りの数字の並び数で割り、各位置に来る数字を決める
    remaining = sorted(digits)
    index = k - 1  # 0 始まりに直す
    result = []
    for i in range(len(remaining), 0, -1):
        block = factorial(i - 1)
        q, index = divmod(index, block)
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
