from math import isqrt


def fits(square, pattern):
    s = str(square)
    if len(s) != len(pattern):
        return False
    return all(p == "_" or p == c for p, c in zip(pattern, s))


def solve(pattern):
    length = len(pattern)
    lo = isqrt(int(pattern.replace("_", "0")) - 1) + 1
    hi = isqrt(int(pattern.replace("_", "9")))
    if lo > hi:
        raise ValueError("該当する数がない")

    # n^2 の下位 j 桁は n の下位 j 桁だけで決まるので、下の桁から候補を絞り込む
    k = min(len(str(hi)) // 2, length)
    tails = [0]
    for j in range(k):
        unit = 10**j
        want = pattern[length - 1 - j]
        new_tails = []
        for t in tails:
            for d in range(10):
                x = t + d * unit
                if want == "_" or (x * x // unit) % 10 == int(want):
                    new_tails.append(x)
        tails = new_tails

    step = 10**k
    found = []
    for t in tails:
        first = lo + (t - lo) % step
        for n in range(first, hi + 1, step):
            if fits(n * n, pattern):
                found.append(n)
    if len(found) != 1:
        raise ValueError(f"解が一意でない: {found}")
    return found[0]


def test_example():
    for pattern, expected in [("1_2_3_4", 1312), ("9_8_7_6", 3144), ("3_1_4_1", 1979)]:
        b = solve(pattern)
        assert b == expected


def test_tema():
    b = solve("1_2_3_4_5_6_7_8_9_0")
    expected = 1389019170
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve("1_2_3_4_5_6_7_8_9_0")
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
