from itertools import count


def is_bouncy(n):
    """増加数でも減少数でもないとき True を返す。"""
    s = str(n)
    increasing = "".join(sorted(s))
    return s != increasing and s != increasing[::-1]


def solve(p):
    """はずみ数の割合がちょうど p% になる最小の正の整数を返す。"""
    if not 0 <= p < 100:
        # 1 ははずみ数ではないため、割合が 100% になることはない
        raise ValueError("p は 0 以上 100 未満で指定してください")

    bouncy = 0
    for n in count(1):
        if is_bouncy(n):
            bouncy += 1
        # 誤差を避けるため、bouncy / n == p / 100 を整数で比べる
        if bouncy * 100 == n * p:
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
