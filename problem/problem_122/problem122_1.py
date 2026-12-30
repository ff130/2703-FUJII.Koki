def _reachable(chain, k, rest):
    """chain に、あと rest 回の掛け算を加えて k を作れるかを返す。"""
    last = chain[-1]
    if rest == 1:
        return any(k - a in chain for a in chain)

    # 1回の掛け算で、最大の指数は高々2倍にしかならない
    limit = last << rest
    if k % 2 == 1:
        # k が奇数なら、最後の掛け算は異なる2つの値の積なので、上限が 3/4 倍になる
        limit = limit // 4 * 3
    if limit < k:
        return False

    # 指数は小さい順に作るとしてよいので、last より大きく k より小さい和だけを試す
    candidates = {a + b for a in chain for b in chain if last < a + b < k}
    for e in sorted(candidates, reverse=True):
        chain.append(e)
        found = _reachable(chain, k, rest - 1)
        chain.pop()
        if found:
            return True
    return False


def solve(k):
    """n^k を求めるのに必要最低限な掛け算の回数 m(k) を返す。"""
    if k == 1:
        return 0
    # 2倍をくり返しても届かない回数は、調べる必要がない
    count = (k - 1).bit_length()
    while not _reachable([1], k, count):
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
