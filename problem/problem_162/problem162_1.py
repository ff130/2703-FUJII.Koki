from itertools import combinations


def solve(n):
    # 包除原理: 0, 1, A のうち除外する集合 T を選び、T の数字を使わない並びを数える
    required = ["0", "1", "A"]
    total = 0
    for size in range(len(required) + 1):
        for excluded in combinations(required, size):
            allowed = 16 - size
            # 先頭に使える数字(0 以外で、除外されていないもの)
            first = 15 - sum(1 for d in excluded if d != "0")
            count = sum(first * allowed ** (k - 1) for k in range(1, n + 1))
            total += (-1) ** size * count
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
