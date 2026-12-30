def solve(n):
    """1/x + 1/y = 1/n (x <= y) を満たす正の整数解の個数を返す。

    (x - n)(y - n) = n^2 と変形できるので、個数は (d(n^2) + 1) / 2。
    n = Π p^e のとき d(n^2) = Π (2e + 1)。
    """
    divisors = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        divisors *= 2 * e + 1
        p += 1
    if n > 1:
        divisors *= 3
    return (divisors + 1) // 2


def square_divisor_counts(size):
    """n = 0〜size について、d(n^2) の一覧をふるいで求める(0 番目は未使用)。"""
    counts = [1] * (size + 1)
    for p in range(2, size + 1):
        if counts[p] != 1:  # p より小さい素因数を持つので、素数ではない
            continue
        # p^e の倍数で、係数を (2e - 1) から (2e + 1) に置き換える
        e = 1
        power = p
        while power <= size:
            for m in range(power, size + 1, power):
                counts[m] = counts[m] // (2 * e - 1) * (2 * e + 1)
            e += 1
            power *= p
    return counts


def find_min_n(limit):
    """solve(n) が limit を超える最小の正の整数 n を返す。

    範囲を2倍ずつ広げながら、全部の n を小さい順に調べる。
    """
    size = 1024
    while True:
        counts = square_divisor_counts(size)
        for n in range(1, size + 1):
            if (counts[n] + 1) // 2 > limit:
                return n
        size *= 2


def test_example():
    b = solve(4)
    expected = 3
    assert b == expected


def test_tema():
    b = find_min_n(1000)
    expected = 180180
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = find_min_n(1000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
