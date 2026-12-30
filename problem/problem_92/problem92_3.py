LIMIT = 10**7

# 0〜999 の各数について、各桁の2乗の和を前もって求めておく
SQ3 = [sum(int(c) ** 2 for c in str(i)) for i in range(1000)]

# 行き着く先を覚えておく(1 と 89 は自分自身に行き着く)
_memo = {1: 1, 89: 89}


def digit_square_sum(n):
    """各桁の2乗の和。3桁ずつ表を引いて求める。"""
    s = 0
    while n:
        n, r = divmod(n, 1000)
        s += SQ3[r]
    return s


def solve(m):
    """m から各桁の2乗の和をくり返したとき、最後に行き着く数(1 か 89)を返す。"""
    if m in _memo:
        return _memo[m]
    path = []
    seen = set()
    n = m
    while n not in _memo and n not in seen:
        seen.add(n)
        path.append(n)
        n = digit_square_sum(n)
    end = _memo[n] if n in _memo else n
    # 大きな数まで覚えると辞書が大きくなるので、和として現れうる範囲だけ覚える
    for x in path:
        if x < 1000:
            _memo[x] = end
    return end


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
