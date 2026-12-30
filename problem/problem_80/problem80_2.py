from math import isqrt


def solve(n, d):
    total = 0
    for k in range(1, n + 1):
        r = isqrt(k)
        if r * r == k:
            continue
        # √k × 10^d の整数部分(切り捨て)は d 桁以上あるので、その先頭 d 桁を使う
        digits = str(isqrt(k * 10 ** (2 * d)))[:d]
        total += sum(map(int, digits))
    return total


def test_example():
    b = solve(2, 100)
    expected = 475
    assert b == expected


def test_tema():
    b = solve(100, 100)
    expected = 40886
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(100, 100)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
