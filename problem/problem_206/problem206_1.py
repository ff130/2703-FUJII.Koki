from math import isqrt


def matches(s, pattern):
    return len(s) == len(pattern) and all(p == "_" or p == c for p, c in zip(pattern, s))


def solve(pattern):
    L = len(pattern)
    lo = isqrt(int(pattern.replace("_", "0")) - 1) + 1
    hi = isqrt(int(pattern.replace("_", "9")))
    # 下位 k 桁: n^2 mod 10^k は n mod 10^k だけで決まるので、下の桁から候補を絞る
    k = min(len(str(hi)) // 2, L)
    residues = [0]
    for j in range(1, k + 1):
        mod = 10**j
        p = pattern[L - j]
        nxt = []
        for r in residues:
            for d in range(10):
                x = r + d * 10 ** (j - 1)
                if p == "_" or (x * x // 10 ** (j - 1)) % 10 == int(p):
                    nxt.append(x)
        residues = nxt
    mod = 10**k
    found = []
    for r in residues:
        start = lo + (r - lo) % mod
        for n in range(start, hi + 1, mod):
            if matches(str(n * n), pattern):
                found.append(n)
    assert len(found) == 1, found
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
