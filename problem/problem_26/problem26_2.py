def cycle_length(d):
    """1/d の循環節の桁数。筆算の余りが再び現れるまでの桁数で求める(割り切れれば0)。"""
    first_pos = {}
    r = 1 % d
    pos = 0
    while r != 0 and r not in first_pos:
        first_pos[r] = pos
        r = r * 10 % d
        pos += 1
    return 0 if r == 0 else pos - first_pos[r]


def solve(n):
    return max(range(2, n), key=cycle_length)


def test_example():
    b = solve(11)
    expected = 7
    assert b == expected


def test_tema():
    b = solve(1000)
    expected = 983
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
