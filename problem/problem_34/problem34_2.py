from itertools import combinations_with_replacement
from math import factorial


def digit_counts(x, b):
    counts = [0] * b
    n = 0
    while x:
        x, r = divmod(x, b)
        counts[r] += 1
        n += 1
    return counts, n


def solve(b=10):
    fact = [factorial(d) for d in range(b)]
    # k 桁の数の最小値 b^(k-1) が、階乗和の最大値 k*(b-1)! を超える k 以上は不要
    max_k = 1
    while b ** max_k <= (max_k + 1) * fact[b - 1]:
        max_k += 1
    found = set()
    # 和は桁の順番によらないので、桁の多重集合ごとに調べる
    for k in range(1, max_k + 1):
        for combo in combinations_with_replacement(range(b), k):
            s = sum(fact[d] for d in combo)
            counts, n = digit_counts(s, b)
            if n != k:
                continue
            expected_counts = [0] * b
            for d in combo:
                expected_counts[d] += 1
            if counts == expected_counts:
                found.add(s)
    found -= {1, 2}
    return sum(found)


def test_example():
    b = solve(4)
    expected = 7
    assert b == expected
    b = solve(5)
    expected = 49
    assert b == expected
    b = solve(9)
    expected = 41282
    assert b == expected


def test_tema():
    b = solve(10)
    expected = 40730
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(10)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
