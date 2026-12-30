def solve(k):
    """桁の並べ替えで得られる立方数がちょうど k 個ある、最小の立方数を返す。

    桁数ごとに立方数をすべて集め、各数字の出現回数(並べ替えた文字列)で分類する。
    同じ桁数の立方数を全部数え終えてから判定するので、「ちょうど k 個」を正しく判定できる。
    先頭が 0 の並べ替えは桁数が変わるため、同じ桁数の中だけで数えれば自然に除外される。
    """
    n = 1
    digits = 1
    while True:
        groups = {}
        limit = 10 ** digits
        while n ** 3 < limit:
            c = n ** 3
            key = "".join(sorted(str(c)))
            groups.setdefault(key, []).append(c)
            n += 1
        candidates = [g[0] for g in groups.values() if len(g) == k]
        if candidates:
            return min(candidates)
        digits += 1


def test_example():
    b = solve(3)
    expected = 41063625
    assert b == expected


def test_tema():
    b = solve(5)
    expected = 127035954683
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(5)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
