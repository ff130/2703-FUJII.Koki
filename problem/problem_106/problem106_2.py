from itertools import combinations


def solve(n):
    """和が等しいかを確かめる必要がある部分集合の対の個数を、列挙して返す。

    要素数が異なる対は、第二のルールで和が異なると決まるため、
    要素数が等しい対だけを調べる。要素は添字(小さい順の番号)で表す。
    """
    count = 0
    for k in range(1, n // 2 + 1):
        for b in combinations(range(n), k):
            # 最小の要素を b 側に固定し、同じ対を二重に数えないようにする
            rest = [i for i in range(b[0] + 1, n) if i not in b]
            for c in combinations(rest, k):
                # b[0] < c[0] なので、和が異なると決まるのは c が常に大きい場合だけ
                if any(x > y for x, y in zip(b, c)):
                    count += 1
    return count


def test_example():
    b = solve(4)
    expected = 1
    assert b == expected

    b = solve(7)
    expected = 70
    assert b == expected


def test_tema():
    b = solve(12)
    expected = 21384
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(12)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
