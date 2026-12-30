LIMIT = 10**7

# 0〜9999 の各数について、各桁の2乗の和を前もって求めておく
SQ = [0] * 10000
for _i in range(1, 10000):
    SQ[_i] = SQ[_i // 10] + (_i % 10) ** 2


def digit_square_sum(n):
    """各桁の2乗の和。4桁ずつ表を引いて求める。"""
    s = 0
    while n:
        n, r = divmod(n, 10000)
        s += SQ[r]
    return s


def _end(n):
    """同じ数が現れるまで列をたどり、行き着く数(1 か 89)を返す。"""
    seen = set()
    while n not in seen:
        if n == 1 or n == 89:
            return n
        seen.add(n)
        n = digit_square_sum(n)
    return n


# 各桁の2乗の和は、8桁以下なら 8*81 = 648 以下になる。
# 1〜648 の行き着く先を前もって求めておく(0 は使わない)。
SMALL = 8 * 81
END = [0] + [_end(n) for n in range(1, SMALL + 1)]


def solve(m):
    """m から各桁の2乗の和をくり返したとき、最後に行き着く数(1 か 89)を返す。"""
    if m <= SMALL:
        return END[m]
    s = digit_square_sum(m)
    if s <= SMALL:
        return END[s]
    return _end(s)


def count_89(limit):
    return sum(1 for m in range(1, limit) if solve(m) == 89)


def test_example():
    b = solve(44)
    expected = 1
    assert b == expected
    b = solve(85)
    expected = 89
    assert b == expected


def test_tema():
    b = count_89(LIMIT)
    expected = 8581146
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = count_89(LIMIT)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
