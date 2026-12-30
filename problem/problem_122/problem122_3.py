def _can_make(k, chain, rest):
    """指数の列 chain に、あと rest 回の掛け算を加えて k を作れるかを返す。"""
    if rest == 1:
        return any(k - a in chain for a in chain)

    # 残りの掛け算で届く最大の指数を見積もる。1回ごとに高々2倍になる。
    # k が奇数なら、最後は異なる2つの値の積なので、高々 1.5 倍になる
    largest = chain[-1]
    reach = largest << rest if k % 2 == 0 else 3 * largest << (rest - 2)
    if reach < k:
        return False

    # 指数は小さい順に作るとしてよいので、largest より大きい和だけを試す
    sums = {a + b for a in chain for b in chain if largest < a + b < k}
    return any(
        _can_make(k, chain + (e,), rest - 1) for e in sorted(sums, reverse=True)
    )


def solve(k):
    """n^k を求めるのに必要最低限な掛け算の回数 m(k) を返す。"""
    if k == 1:
        return 0
    # r 回で作れる指数は 2^r 以下なので、2^r >= k となる最小の r から調べる
    count = (k - 1).bit_length()
    while not _can_make(k, (1,), count):
        count += 1
    return count


def test_example():
    b = solve(15)
    expected = 5
    assert b == expected


def test_tema():
    b = sum(solve(k) for k in range(1, 201))
    expected = 1582
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = sum(solve(k) for k in range(1, 201))
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
