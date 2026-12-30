from itertools import combinations_with_replacement


def solve(p):
    powers = [d**p for d in range(10)]

    # k 桁の数の各桁の p 乗の和は最大 k * 9^p。
    # 10^(k-1) > k * 9^p となる k の桁数では一致し得ないので、
    # 桁数は k - 1 までを考えれば十分。
    k = 1
    while 10 ** (k - 1) <= k * powers[9]:
        k += 1
    width = k - 1

    # 桁の和は桁の並び順によらないため、桁の多重集合(先頭の 0 埋めを含む)だけを列挙する。
    # 各数は、width 桁に 0 埋めした桁の多重集合とちょうど1対1に対応する。
    total = 0
    for digits in combinations_with_replacement(range(10), width):
        s = sum(powers[d] for d in digits)
        if s <= 1:
            continue
        text = str(s)
        if len(text) > width:
            continue
        if tuple(sorted(map(int, text.zfill(width)))) == digits:
            total += s
    return total


def test_example():
    b = solve(4)
    expected = 19316
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 443839
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
