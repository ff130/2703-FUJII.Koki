def cycle_length(d):
    """1/d の小数部の循環節の桁数を、筆算の余りの再出現から求める(有限小数なら0)。"""
    seen = {}
    r = 1 % d
    pos = 0
    while r != 0 and r not in seen:
        seen[r] = pos
        r = r * 10 % d
        pos += 1
    return 0 if r == 0 else pos - seen[r]


def solve(n):
    best_d, best_len = 0, -1
    for d in range(2, n):
        length = cycle_length(d)
        if length > best_len:
            best_d, best_len = d, length
    return best_d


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
