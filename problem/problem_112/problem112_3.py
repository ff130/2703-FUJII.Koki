from itertools import combinations_with_replacement, count, pairwise


def non_bouncy_numbers():
    """増加数または減少数を、小さい順に生成する。"""
    for length in count(1):
        increasing = combinations_with_replacement("123456789", length)
        decreasing = combinations_with_replacement("9876543210", length)
        numbers = {int("".join(d)) for d in increasing}
        numbers |= {int("".join(d)) for d in decreasing if d[0] != "0"}
        yield from sorted(numbers)


def solve(p):
    """はずみ数の割合がちょうど p% になる最小の正の整数を返す(p は整数)。"""
    if not 0 <= p < 100:
        # 1 ははずみ数ではないため、割合が 100% になることはない
        raise ValueError("p は 0 以上 100 未満で指定してください")

    # current 以上 following 未満の n では、はずみ数でない数はちょうど c 個。
    # よって条件は c / n == (100 - p) / 100、つまり n == 100 * c / (100 - p)
    for c, (current, following) in enumerate(pairwise(non_bouncy_numbers()), 1):
        n, remainder = divmod(100 * c, 100 - p)
        if remainder == 0 and current <= n < following:
            return n


def test_example():
    b = solve(50)
    expected = 538
    assert b == expected

    b = solve(90)
    expected = 21780
    assert b == expected


def test_tema():
    b = solve(99)
    expected = 1587000
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(99)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
